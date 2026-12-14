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