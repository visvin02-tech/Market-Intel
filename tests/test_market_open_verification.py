from datetime import datetime, timezone
from market_open_verification import evaluate_sources

def src(name, role, group, state="OPEN", quotes=None):
    return {"name":name,"role":role,"group":group,"status":"FRESH","market_status":state,
            "quotes":quotes or {}}

def test_unconfigured_fails_closed():
    result=evaluate_sources([])
    assert result["decision_gate"]=="NO TRADE"
    assert result["status"]=="NO_SOURCES_CONFIGURED"

def test_official_open_without_independent_quotes_is_no_trade():
    result=evaluate_sources([src("NSE","official_exchange","exchange_nse")])
    assert result["status"]=="EXCHANGE_OPEN_BUT_FEED_CONFIRMATION_INCOMPLETE"
    assert result["decision_gate"]=="NO TRADE"

def test_live_open_requires_official_and_two_quote_groups_crosschecked():
    quotes={"NIFTY":{"ltp":25000.0}}
    sources=[
        src("NSE","official_exchange","exchange_nse"),
        src("BrokerA","broker","broker_primary",quotes=quotes),
        src("Vendor","licensed_vendor","licensed_vendor",quotes={"NIFTY":{"ltp":25010.0}}),
    ]
    result=evaluate_sources(sources)
    assert result["status"]=="VERIFIED_LIVE_OPEN"
    assert result["decision_gate"]=="OPENING_VERIFICATION_PASS"

def test_conflicting_quotes_do_not_pass():
    sources=[
        src("NSE","official_exchange","exchange_nse"),
        src("BrokerA","broker","broker_primary",quotes={"NIFTY":{"ltp":25000.0}}),
        src("Vendor","licensed_vendor","licensed_vendor",quotes={"NIFTY":{"ltp":25300.0}}),
    ]
    result=evaluate_sources(sources)
    assert result["decision_gate"]=="NO TRADE"
    assert result["cross_source_price_check"]=="INSUFFICIENT"

def test_preopen_is_indicative_only():
    result=evaluate_sources([src("NSE","official_exchange","exchange_nse",state="PREOPEN")])
    assert result["status"]=="PREOPEN_INDICATIVE_ONLY"
    assert result["decision_gate"]=="NO TRADE"
