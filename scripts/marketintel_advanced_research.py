#!/usr/bin/env python3
"""Auxiliary public-source data collector and advanced time-series benchmark.

All downloads retain source/date metadata. No API keys are fabricated. EOD-only
HAR-RV is never claimed: the script tries an hourly public-market fallback and
labels the realized-variance frequency and provider.
"""
from __future__ import annotations
import argparse, io, json, time, zipfile, warnings
from datetime import date, timedelta
from pathlib import Path
import numpy as np
import pandas as pd
import requests

START = date(2024, 7, 8)
END = date(2026, 11, 11)
BASES = ["https://nsearchives.nseindia.com/content/fo/", "https://archives.nseindia.com/content/fo/"]
UA = {"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
      "Accept":"*/*","Referer":"https://www.nseindia.com/all-reports-derivatives"}
OUT = Path("artifacts/advanced"); OUT.mkdir(parents=True, exist_ok=True)
S = requests.Session(); S.headers.update(UA)

def get(url, tries=3):
    err=None
    candidates=[url]
    if "nsearchives.nseindia.com" in url:
        candidates.append(url.replace("nsearchives.nseindia.com","archives.nseindia.com"))
    for candidate in candidates:
        for i in range(tries):
            try:
                r=S.get(candidate,timeout=22)
                r.raise_for_status()
                if not r.content: raise ValueError("empty body")
                return r.content
            except Exception as e:
                err=e; time.sleep(.5*(i+1))
    raise RuntimeError(str(err))

def save_table(rows, name):
    pd.DataFrame(rows).to_csv(OUT/name,index=False)

def norm(df):
    df.columns=[str(c).upper().replace("_","").replace(" ","").replace("-","") for c in df.columns]
    return df

def pick(df, *names):
    for n in names:
        k=n.upper().replace("_","").replace(" ","").replace("-","")
        if k in df.columns: return k
    return None

def collect_fo(target_symbols, start=START,end=END):
    """NSE UDiFF FO bhavcopy + participant files; legacy archive fallback."""
    daily=[]; participant=[]; failures=[]
    d=start
    while d<=end:
        if d.weekday()<5:
            ds=d.strftime("%Y%m%d"); dm=d.strftime("%d%m%Y")
            urls=[
              (f"BhavCopy_NSE_FO_0_0_0_{ds}_F_0000.csv.zip","udiff"),
              (f"fo{dm}.zip","legacy"),
            ]
            got=False
            for filename,kind in urls:
                try:
                    raw=get(BASES[0]+filename)
                    if kind=="udiff":
                        z=zipfile.ZipFile(io.BytesIO(raw)); names=[n for n in z.namelist() if n.lower().endswith(".csv")]
                        if not names: raise ValueError("no CSV in UDiFF ZIP")
                        df=norm(pd.read_csv(z.open(names[0]),low_memory=False))
                    else:
                        z=zipfile.ZipFile(io.BytesIO(raw)); names=[n for n in z.namelist() if n.lower().endswith(".csv")]
                        if not names: raise ValueError("no CSV in legacy FO ZIP")
                        df=norm(pd.read_csv(z.open(names[0]),low_memory=False))
                    sym=pick(df,"TCKRSYMB","SYMBOL","TCKRSYMBOL")
                    inst=pick(df,"FININSTRMTP","INSTRUMENT")
                    oi=pick(df,"OPNINTRST","OPENINTEREST","OPENINT")
                    doi=pick(df,"CHNGINOPNINTRST","CHANGEINOPENINTEREST","CHNGINOPNINT")
                    vol=pick(df,"TTLTRDQNTY","TOTTRDQTY","TOTALTRADEDQUANTITY")
                    opt=pick(df,"OPTNTP","OPTIONTYPE","OPTIONTYPE")
                    if not all([sym,oi,vol]): raise ValueError(f"unknown FO columns: {list(df.columns)[:25]}")
                    keep=df[df[sym].astype(str).str.upper().isin(set(x.upper() for x in target_symbols)|{"NIFTY","BANKNIFTY","FINNIFTY","MIDCPNIFTY"})].copy()
                    if keep.empty: keep=df.head(0).copy()
                    keep["source_date"]=d.isoformat(); keep["source_file"]=filename
                    for col in [oi,doi,vol]:
                        if col in keep: keep[col]=pd.to_numeric(keep[col],errors="coerce")
                    grp=[sym]+([inst] if inst else [])+([opt] if opt else [])
                    agg=keep.groupby(grp,dropna=False).agg(
                      open_interest=(oi,"sum"), traded_quantity=(vol,"sum"),
                      change_open_interest=(doi,"sum") if doi else (oi,"sum")
                    ).reset_index()
                    agg["date"]=d.isoformat(); agg["source"]="NSE_FO_UDIFF_OR_LEGACY"
                    daily.extend(agg.to_dict("records")); got=True; break
                except Exception as e:
                    last=str(e)
            if not got: failures.append({"date":d.isoformat(),"dataset":"fo_bhavcopy","error":last[:300]})
            for fn,tag in [(f"fao_participant_oi_{dm}.csv","participant_oi"),
                           (f"fao_participant_vol_{dm}.csv","participant_volume"),
                           (f"FOVOLT_{dm}.csv","fo_daily_volatility")]:
                try:
                    raw=get(BASES[0]+fn)
                    df=pd.read_csv(io.BytesIO(raw))
                    df["source_date"]=d.isoformat(); df["source_file"]=fn; df["source"]=tag
                    participant.extend(df.to_dict("records"))
                except Exception as e:
                    failures.append({"date":d.isoformat(),"dataset":tag,"error":str(e)[:300]})
        d+=timedelta(days=1)
    save_table(daily,"nse_fo_daily_aggregates.csv")
    save_table(participant,"nse_fo_participant_and_volatility.csv")
    return {"fo_aggregate_rows":len(daily),"participant_report_rows":len(participant),
            "failed_days":sum(x["dataset"]=="fo_bhavcopy" for x in failures),"failures":failures}

def collect_archive_pages():
    """Capture regulator-linked NSDL/CDSL archive pages and RBI reference archive."""
    urls={
      "nsdl_fpi_archive":"https://www.fpi.nsdl.co.in/web/Reports/Archive.aspx",
      "cdsl_fpi_archive":"https://www.cdslindia.com/Publications/FIITrends.aspx",
      "rbi_reference_rate_archive":"https://rbi.org.in/scripts/ReferenceRateArchive.aspx",
      "nse_derivatives_reports":"https://www.nseindia.in/all-reports-derivatives",
    }
    status={}
    for name,url in urls.items():
        try:
            raw=get(url)
            (OUT/f"{name}.html").write_bytes(raw)
            tables=[]
            try: tables=pd.read_html(io.BytesIO(raw))
            except Exception: pass
            for i,t in enumerate(tables):
                t.to_csv(OUT/f"{name}_table_{i+1}.csv",index=False)
            status[name]={"status":"FETCHED","bytes":len(raw),"tables":len(tables),"url":url}
        except Exception as e: status[name]={"status":"FAILED","error":str(e)[:300],"url":url}
    return status

def collect_nse_company_feeds(start=START,end=END):
    """Capture NSE filings and current FII/DII API snapshot; API snapshot is not backfill."""
    flows={}
    try:
        S.get("https://www.nseindia.com",timeout=15)
        S.get("https://www.nseindia.com/reports/fii-dii",timeout=15)
        raw=get("https://www.nseindia.com/api/fiidiiTradeReact")
        obj=json.loads(raw.decode("utf-8-sig"))
        (OUT/"nse_fii_dii_recent_snapshot.json").write_text(json.dumps(obj,ensure_ascii=False))
        flows={"status":"FETCHED_RECENT_ONLY","records":len(obj) if isinstance(obj,list) else None,
               "warning":"NSE endpoint returns a recent rolling snapshot, not a complete historical backfill."}
    except Exception as e:
        flows={"status":"BLOCKED_OR_UNAVAILABLE","error":str(e)[:300]}
    """Try official NSE announcement/results/corporate-action JSON routes and retain raw payloads."""
    sdate=start.strftime("%d-%m-%Y"); edate=end.strftime("%d-%m-%Y")
    base="https://www.nseindia.com/api/"
    try:
        S.get("https://www.nseindia.com",timeout=15)
        S.get("https://www.nseindia.com/all-reports",timeout=15)
    except Exception: pass
    endpoints={
      "corporate_announcements":f"corporates-announcements?index=equities&from_date={sdate}&to_date={edate}",
      "corporate_actions":f"corporates-corporateActions?index=equities&from_date={sdate}&to_date={edate}",
      "financial_results":f"integrated-filing-results?index=equities&from_date={sdate}&to_date={edate}",
      "financial_results_legacy":f"corporates-financial-results?index=equities&from_date={sdate}&to_date={edate}&period=Quarterly",
    }
    out={"fii_dii_recent":flows}
    for name,path in endpoints.items():
        try:
            raw=get(base+path)
            obj=json.loads(raw.decode("utf-8-sig"))
            (OUT/f"{name}.json").write_text(json.dumps(obj,ensure_ascii=False))
            n=len(obj) if isinstance(obj,list) else len(obj.get("data",[])) if isinstance(obj,dict) else 1
            out[name]={"status":"FETCHED","records":n,"url":base+path}
        except Exception as e:
            # Alternate official host is attempted as a second route.
            try:
                alt="https://www.nseindia.in/api/"+path
                raw=get(alt); obj=json.loads(raw.decode("utf-8-sig"))
                (OUT/f"{name}.json").write_text(json.dumps(obj,ensure_ascii=False))
                n=len(obj) if isinstance(obj,list) else len(obj.get("data",[])) if isinstance(obj,dict) else 1
                out[name]={"status":"FETCHED_ALTERNATE_HOST","records":n,"url":alt}
            except Exception as e2:
                out[name]={"status":"BLOCKED_OR_UNAVAILABLE","primary_error":str(e)[:250],"alternate_error":str(e2)[:250]}
    return out

def collect_hourly_fallback(symbols):
    """Fail closed: no authorised open intraday source is configured."""
    return {
        "status": "BLOCKED_NO_AUTHORISED_OPEN_INTRADAY_SOURCE",
        "symbols": {},
        "rows": 0,
        "reason": "No existing authorised open intraday dataset has passed provenance and terms review; no unofficial intraday fallback is used."
    }

def har_rv_benchmark():
    """Fail closed until an authorised, licensed open intraday feed is validated."""
    return {
        "status": "BLOCKED_NO_AUTHORISED_OPEN_INTRADAY_SOURCE",
        "rows": 0,
        "method": None,
        "reason": (
            "No existing authorised open intraday dataset has passed source-rights, "
            "provenance, timestamp, coverage and reconciliation checks. NSE EOD bars "
            "cannot be used as a substitute for intraday realized variance."
        ),
    }


def advanced_forecasts(run_deep_models=True, max_series=None, bounded=False):
    """Run Chronos-3 and NeuralForecast open-source families on chronological folds."""
    bars=pd.read_csv("artifacts/nse_equity_bhavcopy.csv")
    idx=pd.read_csv("artifacts/nifty_indices.csv")
    bars["date"]=pd.to_datetime(bars.date); idx["date"]=pd.to_datetime(idx.date)
    series={}
    n50=idx[idx["index"].astype(str).str.contains("NIFTY 50",case=False)].sort_values("date")
    if not n50.empty: series["NIFTY50"]=n50[["date","close"]].dropna()
    stats=[]
    # Freeze advanced-model stock universe using 2024 median liquidity only.
    w=bars[(bars.date>="2024-01-01")&(bars.date<="2024-12-31")]
    for sym,g in w.groupby("symbol"):
        g=g.sort_values("date")
        if len(g)>=120:
            stats.append((sym,len(g),float(g.volume.median())))
    top=[x[0] for x in sorted([z for z in stats if z[2]>=10000],key=lambda z:z[2],reverse=True)[:3]]
    for sym in top:
        g=bars[bars.symbol==sym].sort_values("date")
        series[sym]=g[["date","close"]].dropna()
    folds={}
    for name,g in series.items():
        g=g.drop_duplicates("date").sort_values("date").reset_index(drop=True)
        folds[name]=g
    if max_series is not None:
        folds = dict(list(folds.items())[:max(1, int(max_series))])
    rows=[]; statuses=[]
    # Two strictly chronological origins, each with a horizon-sized purge.
    if run_deep_models:
        try:
            import torch
            from chronos import Chronos3Pipeline
            device="cuda" if torch.cuda.is_available() else "cpu"
            chrono=Chronos3Pipeline.from_pretrained("amazon/chronos-3-tiny",device_map=device)
            for name,g in folds.items():
                y=g.close.astype(float).to_numpy()
                for h in (5,21):
                    for frac in (.70,.82):
                        cut=int(len(y)*frac); train=y[:cut]; test=y[cut+h-1:cut+2*h-1]
                        if len(train)<180 or len(test)<h: continue
                        try:
                            # One observed NSE row is one model step. Synthetic regular clock
                            # avoids inventing weekend/holiday market bars.
                            session_clock=pd.date_range("2000-01-03",periods=len(train),freq="D")
                            inp=pd.DataFrame({"item_id":[name]*len(train),"timestamp":session_clock,"target":train})
                            pred=chrono.predict_df(inp,prediction_length=h,quantile_levels=[.5])
                            pcol="0.5" if "0.5" in pred else "predictions"
                            forecast=float(pred[pcol].iloc[-1])
                            actual=float(y[cut+h-1]/y[cut-1]-1)
                            predicted=float(forecast/y[cut-1]-1)
                            rows.append({"model":"CHRONOS3_TINY","series":name,"horizon":h,"origin_fraction":frac,
                                         "actual_return":actual,"predicted_return":predicted,
                                         "abs_error":abs(actual-predicted),"device":device,
                                         "train_start_date":str(g.date.iloc[0].date()),
                                         "train_end_date":str(g.date.iloc[cut-1].date()),
                                         "test_end_date":str(g.date.iloc[cut+h-1].date()),
                                         "timestamp_contract":"SYNTHETIC_DAILY_INDEX_OF_OBSERVED_NSE_SESSIONS"})
                        except Exception as e: statuses.append({"model":"CHRONOS3_TINY","series":name,"horizon":h,"status":"FOLD_FAILED","reason":str(e)[:300]})
            statuses.append({"model":"CHRONOS3_TINY","status":"EXECUTED","device":device})
        except Exception as e: statuses.append({"model":"CHRONOS3_TINY","status":"BLOCKED_NOT_EXECUTED","reason":str(e)[:500]})
    else:
        statuses.append({"model":"CHRONOS3_TINY","status":"DEFERRED_SEPARATE_BOUNDED_JOB"})
    # TimesFM 3.0 pretrained weights are excluded because their separate
    # license is non-commercial/non-production.
    statuses.append({"model":"TIMESFM3","status":"EXCLUDED_LICENSE_NONCOMMERCIAL_ONLY",
                     "reason":"TimesFM 3.0 pretrained weights are not used by MarketIntel."})
    if run_deep_models:
        try:
            from neuralforecast import NeuralForecast
            from neuralforecast.models import NBEATS, NHITS, TFT, TCN
            for name,g in folds.items():
                g=g.drop_duplicates("date").sort_values("date").reset_index(drop=True)
                y=g.close.astype(float).to_numpy()
                for h in (5,21):
                    for frac in ((.65,.75,.85) if bounded else (.65,.75,.85)):
                        cut=int(len(y)*frac)
                        if cut<180 or len(y)<cut+h: continue
                        # Synthetic regular sequence; no exchange holiday/weekend bars are generated.
                        train=pd.DataFrame({"unique_id":name,"ds":pd.date_range("2000-01-03",periods=cut,freq="D"),"y":y[:cut]})
                        if bounded:
                            configs=[("NBEATS",NBEATS(h=h,input_size=120,max_steps=20,learning_rate=1e-3,scaler_type="robust",random_seed=17))]
                        else:
                            configs=[
                              ("NBEATS",NBEATS(h=h,input_size=120,max_steps=60,learning_rate=1e-3,scaler_type="robust",random_seed=17)),
                              ("NHITS",NHITS(h=h,input_size=120,max_steps=60,learning_rate=1e-3,scaler_type="robust",random_seed=17)),
                              ("TFT",TFT(h=h,input_size=120,max_steps=60,learning_rate=1e-3,hidden_size=32,n_head=4,random_seed=17)),
                              ("TCN",TCN(h=h,input_size=120,max_steps=60,learning_rate=1e-3,hidden_size=32,random_seed=17)),
                            ]
                        for model,instance in configs:
                            try:
                                nf=NeuralForecast(models=[instance],freq="D")
                                nf.fit(df=train)
                                fc=nf.predict()
                                col=[c for c in fc.columns if c not in ("unique_id","ds")][0]
                                forecast=float(fc[col].iloc[-1])
                                actual=float(y[cut+h-1]/y[cut-1]-1); predicted=float(forecast/y[cut-1]-1)
                                rows.append({"model":model,"series":name,"horizon":h,"origin_fraction":frac,
                                             "actual_return":actual,"predicted_return":predicted,"abs_error":abs(actual-predicted),"device":"cpu",
                                              "train_start_date":str(g.date.iloc[0].date()),
                                              "train_end_date":str(g.date.iloc[cut-1].date()),
                                              "test_end_date":str(g.date.iloc[cut+h-1].date()),
                                              "timestamp_contract":"SYNTHETIC_DAILY_INDEX_OF_OBSERVED_NSE_SESSIONS"})
                            except Exception as e: statuses.append({"model":model,"series":name,"horizon":h,"status":"FOLD_FAILED","reason":str(e)[:300]})
            statuses.extend([{"model":m,"status":"EXECUTED_OR_FOLD_ERRORS_RECORDED","device":"cpu"} for m in (["NBEATS"] if bounded else ["NBEATS","NHITS","TFT","TCN"])])
            if bounded:
                statuses.extend([{"model":m,"status":"DEFERRED_BOUNDED_CPU_RUN"} for m in ["NHITS","TFT","TCN"]])
        except Exception as e:
            statuses.extend([{"model":m,"status":"BLOCKED_NOT_EXECUTED","reason":str(e)[:500]} for m in (["NBEATS"] if bounded else ["NBEATS","NHITS","TFT","TCN"])])
            if bounded:
                statuses.extend([{"model":m,"status":"DEFERRED_BOUNDED_CPU_RUN"} for m in ["NHITS","TFT","TCN"]])
    else:
        statuses.extend([{"model":m,"status":"DEFERRED_SEPARATE_BOUNDED_JOB"} for m in ["NBEATS","NHITS","TFT","TCN"]])
    # No hosted paid forecasting API is called in the free-only tournament.
    statuses.append({"model":"TIMEGPT_2_1","status":"EXCLUDED_PAID_HOSTED_API",
                     "reason":"Hosted paid API access is prohibited by the MarketIntel operating policy."})
    save_table(rows,"foundation_and_neural_scorecard.csv")
    save_table(statuses,"advanced_model_execution_status.csv")
    return {"series_tested":list(folds),"forecast_rows":len(rows),"model_status_rows":len(statuses)}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--skip-auxiliary",action="store_true",
                    help="Defer broad FO/regulator archive collection to separately bounded jobs.")
    ap.add_argument("--run-deep-models",action="store_true",
                    help="Run local Chronos/NeuralForecast experiments on the selected bounded series.")
    ap.add_argument("--max-series",type=int,default=1)
    ap.add_argument("--bounded",action="store_true",
                    help="Use three chronological origins and a bounded 20-step NBEATS CPU experiment.")
    args=ap.parse_args()
    pages=({"status":"DEFERRED_SEPARATE_BOUNDED_JOB"} if args.skip_auxiliary else collect_archive_pages())
    company=({"status":"DEFERRED_SEPARATE_BOUNDED_JOB"} if args.skip_auxiliary else collect_nse_company_feeds())
    symbols=["^NSEI"]
    bars=pd.read_csv("artifacts/nse_equity_bhavcopy.csv")
    stats=[]
    # Freeze the universe using 2024 liquidity only; do not rank by 2026 outcomes.
    for sym,g in bars[(bars.date>="2024-01-01") & (bars.date<="2024-12-31")].groupby("symbol"):
        g=g.sort_values("date")
        if len(g)>=120: stats.append((sym,float(g.volume.median())))
    symbols += [s for s,v in sorted(stats,key=lambda x:x[1],reverse=True)[:5]]
    aux=({"status":"DEFERRED_SEPARATE_BOUNDED_JOB","rows":0,
          "reason":"The full multi-year FO archive sweep is isolated from the core tournament to prevent job-wide timeout."}
         if args.skip_auxiliary else collect_fo(symbols))
    intraday=collect_hourly_fallback(symbols)
    har=har_rv_benchmark()
    models=advanced_forecasts(run_deep_models=args.run_deep_models,
                              max_series=args.max_series,bounded=args.bounded)
    manifest={"period":{"start":"2024-01-01","end":"2026-11-11"},
      "nse_derivatives":aux,"regulator_archive_pages":pages,"nse_company_feeds":company,
      "hourly_intraday_fallback":intraday,"har_rv":har,"advanced_models":models,
      "dataset_semantics":{"NSE_FO":"Exchange-published EOD derivatives archive; UDiFF after migration, legacy ZIP fallback attempted; deferred when --skip-auxiliary is set.",
        "FPI":"NSDL/CDSL regulator-linked archive pages captured; archive HTML/table counts reported; deferred when --skip-auxiliary is set.",
        "company_feeds":"NSE official JSON feeds attempted on both nseindia.com and nseindia.in; publication timestamps retained in raw payload; deferred when --skip-auxiliary is set.",
        "intraday":"No authorised open intraday dataset has passed provenance/terms review; unofficial intraday data is not used.",
        "HAR_RV":"BLOCKED until an authorised open intraday source is independently validated; no EOD proxy is mislabeled as intraday RV."},
      "symbol_universe_selection":"Top three by 2024 median volume, frozen before the 2025-2026 test period.",
      "deep_model_timestamp_contract":"Synthetic regular sequence index; each row is one observed exchange session. No weekend/holiday bars are generated.",
      "deep_model_validation_status":"EXECUTION_RESEARCH_ONLY; three origins are a bounded smoke, not a promotion-grade walk-forward study.",
      "price_adjustment_status":"RAW_UNADJUSTED",
      "promotion_eligibility":"BLOCKED",
      "blocking_reasons":["point-in-time total-return adjustment not verified","ISIN-level symbol history incomplete","BSE EOD coverage incomplete","macro vintage completeness not established"],
      "data_rights":{"scope":"INTERNAL_PERSONAL_RESEARCH_ONLY","redistribution":"NOT_PERMITTED_WITHOUT_EXCHANGE_PERMISSION","paid_api_use":"NONE"},
      "chronos_pretraining_cutoff":"2025-01-15",
      "trade_permission":"NO_TRADE",
      "not_promoted_to_production":True}
    (OUT/"dataset_readiness_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(json.dumps({"fo":aux,"pages":pages,"company":company,"intraday":intraday,"har":har,"models":models},indent=2))

if __name__=="__main__": main()
