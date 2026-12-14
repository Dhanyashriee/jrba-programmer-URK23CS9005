import pytest
import algorithms
import billing
import models
import vps
def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2
def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100
def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3
def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out
# ---- my own tests below ----

import json


def test_round_up_kg_fraction_rounds_up():
    assert billing.round_up_kg(4.01) == 5


def test_chargeable_weight_uses_higher_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


def test_parse_amount_accepts_thousands_separator():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980


def test_discount_percent_includes_slab_thresholds():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10


def test_add_line_without_lines_uses_fresh_list():
    billing.add_line("Parcel VPS1001", 100)
    assert billing.add_line("Parcel VPS1002", 90) == [
        {"description": "Parcel VPS1002", "amount": 90}
    ]


def test_invoice_total_includes_first_line():
    assert billing.invoice_total([
        {"amount": 3000},
        {"amount": 2500},
    ]) == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165,
    }
    assert billing.invoice_total([{"amount": 4000}]) == {
        "subtotal": 4000,
        "discount": 0,
        "gst": 720,
        "total": 4720,
    }
    assert billing.invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0,
    }


def test_route_commands_print_found_and_unreachable_routes(capsys):
    assert vps.main([
        "route", "Tiruchirappalli", "Madurai"
    ]) == 0
    assert capsys.readouterr().out == (
        "Tiruchirappalli -> Dindigul -> Madurai (165 km)\n"
    )

    assert vps.main([
        "route", "Tiruchirappalli", "Rameswaram"
    ]) == 0
    assert capsys.readouterr().out == (
        "No route from Tiruchirappalli to Rameswaram\n"
    )


def test_binary_search_missing_and_empty():
    assert algorithms.binary_search([2, 4, 6], 5) == -1
    assert algorithms.binary_search([], 5) == -1


def test_merge_sort_returns_stable_sorted_copy():
    items = [
        {"key": 2, "name": "first"},
        {"key": 1, "name": "middle"},
        {"key": 2, "name": "last"},
    ]
    result = algorithms.merge_sort(items, key=lambda item: item["key"])

    assert [item["name"] for item in result] == ["middle", "first", "last"]
    assert items[0]["name"] == "first"


def test_find_duplicates_returns_sorted_unique_ids():
    assert algorithms.find_duplicates(["VPS2", "VPS1", "VPS2", "VPS1"]) == [
        "VPS1", "VPS2"
    ]


def test_top_k_heaviest_breaks_weight_ties_by_id():
    parcels = [("VPS1002", 4), ("VPS1001", 4), ("VPS1003", 6)]
    assert algorithms.top_k_heaviest(parcels, 2) == ["VPS1003", "VPS1001"]


def test_shortest_route_handles_disconnected_towns():
    graph = algorithms.build_graph([("A", "B", 4), ("C", "D", 7)])

    assert algorithms.shortest_route(graph, "A", "B") == (4, ["A", "B"])
    assert algorithms.shortest_route(graph, "A", "D") == (None, [])
    with pytest.raises(ValueError, match="Unknown town"):
        algorithms.shortest_route(graph, "missing", "A")


def test_parcel_constructor_rejects_bad_id_and_weight():
    with pytest.raises(ValueError, match="Invalid parcel ID"):
        models.StandardParcel("VPS12", "Sender", "Madurai", 1)
    with pytest.raises(ValueError, match="Weight"):
        models.StandardParcel("VPS1001", "Sender", "Madurai", 0)


def test_status_history_and_revenue_exclude_returned_parcels():
    hub = models.Hub("Tiruchirappalli")
    returned = models.make_parcel(
        "VPS1001", "Sender", "Madurai", 2.5, "standard"
    )
    active = models.make_parcel(
        "VPS1002", "Sender", "Thanjavur", 1, "express"
    )
    hub.add(returned)
    hub.add(active)

    with pytest.raises(models.InvalidStatusError):
        active.mark_returned()
    returned.advance_status("IN_TRANSIT")
    returned.mark_returned()

    assert returned.history == ["BOOKED", "IN_TRANSIT", "RETURNED"]
    assert hub.total_revenue() == 90
    assert hub.count_by_status() == {"RETURNED": 1, "BOOKED": 1}


def test_hub_rejects_duplicate_and_finds_parcels():
    hub = models.Hub("Tiruchirappalli")
    parcel = models.make_parcel(
        "VPS1001", "Sender", "Madurai", 2.5, "standard"
    )
    hub.add(parcel)

    with pytest.raises(ValueError, match="Duplicate parcel"):
        hub.add(parcel)
    assert hub.find("VPS1001") is parcel
    assert hub.find("VPS9999") is None


def test_export_command_writes_json(tmp_path):
    output = tmp_path / "nested" / "report.json"

    assert vps.main([
        "export", "data/bookings.csv", str(output)
    ]) == 0
    report = json.loads(output.read_text(encoding="utf-8"))

    assert report["valid_count"] == 11
    assert report["rejected"]


def test_missing_bookings_returns_error_without_traceback(tmp_path, capsys):
    missing = tmp_path / "missing.csv"

    assert vps.main(["summary", str(missing)]) == 1
    error = capsys.readouterr().err
    assert f"Error: file not found: {missing}" in error
    assert "Traceback" not in error


def test_unknown_town_returns_error_without_traceback(capsys):
    assert vps.main(["route", "UnknownTown", "Madurai"]) == 1
    error = capsys.readouterr().err
    assert "Error: Unknown town: UnknownTown" in error
    assert "Traceback" not in error