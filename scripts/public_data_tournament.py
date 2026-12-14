#!/usr/bin/env python3
"""Research-only public-source India market data collection and benchmark.

Current acceptance run: 2020-01-01 to 2026-11-11 with NSE legacy ZIP fallback.

Sources: NSE published full bhavcopy / UDiFF archive, Nifty Indices daily snapshots,
and FRED CSV observations. No credentials, scraping of private endpoints, or orders.
Raw-price winner screening is explicitly NOT corporate-action adjusted.
"""
from __future__ import annotations
import os
import argparse, csv, io, json, time, zipfile
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import requests

NSE_FULL = "https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{d}.csv"
NSE_UDIFF = "https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{d}_F_0000.csv.zip"
NSE_LEGACY = "https://nsearchives.nseindia.com/content/historical/EQUITIES/{year}/{month}/cm{day}{month}{year}bhav.csv.zip"
NIFTY_SNAPSHOT = "https://www.niftyindices.com/Daily_Snapshot/ind_close_all_{d}.csv"
FRED = {
    "usd_inr": "DEXINUS",
    "brent": "DCOILBRENTEU",
    "sp500": "SP500",
    "vix_us": "VIXCLS",
}
SECTOR_KEYS = ("AUTO", "BANK", "CAPITAL GOODS", "CEMENT", "CHEMICALS",
               "CONSUMER DURABLES", "FMCG", "HEALTHCARE", "IT", "MEDIA",
               "METAL", "OIL AND GAS", "PHARMA", "POWER", "REALTY",
               "PSU BANK", "PRIVATE BANK", "FINANCIAL SERVICES", "TELECOM")

def session():
    s = requests.Session()
    s.headers.update({
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
        "Accept": "text/csv,application/zip,*/*",
        "Referer": "https://www.nseindia.com/all-reports",
    })
    return s

def get_bytes(s, url, tries=4):
    last = None
    for attempt in range(tries):
        try:
            r = s.get(url, timeout=25)
            if r.status_code == 403:
                try: s.get("https://www.nseindia.com", timeout=15)
                except Exception: pass
            r.raise_for_status()
            if not r.content: raise ValueError("empty response")
            return r.content
        except Exception as exc:
            last = exc
            time.sleep(0.6 * (attempt + 1))
    raise RuntimeError(f"{url}: {type(last).__name__}: {last}")

def norm_cols(df):
    df.columns = [str(c).strip().upper() for c in df.columns]
    return df

def first_col(df, names):
    for name in names:
        if name in df.columns: return name
    return None

def parse_nse(raw, day, source):
    if source in {"UDIFF", "LEGACY"}:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            names = [n for n in z.namelist() if n.lower().endswith(".csv")]
            if not names: raise ValueError("UDiFF ZIP contains no CSV")
            df = pd.read_csv(z.open(names[0]))
        df = norm_cols(df)
        if source == "UDIFF":
            aliases = {
                "symbol": ["TCKRSYMB"], "series": ["SCTYSRS"], "date": ["TRADDT"],
                "open": ["OPNPRIC"], "high": ["HGHPRIC"], "low": ["LWPRIC"],
                "close": ["CLSPRIC"], "volume": ["TTLTRDQNTY"],
            }
        else:
            aliases = {
                "symbol": ["SYMBOL"], "series": ["SERIES"], "date": ["TIMESTAMP"],
                "open": ["OPEN"], "high": ["HIGH"], "low": ["LOW"],
                "close": ["CLOSE"], "volume": ["TOTTRDQTY"],
            }
    else:
        df = norm_cols(pd.read_csv(io.BytesIO(raw)))
        aliases = {
            "symbol": ["SYMBOL"], "series": ["SERIES"], "date": ["DATE1", "TIMESTAMP"],
            "open": ["OPEN_PRICE", "OPEN"], "high": ["HIGH_PRICE", "HIGH"],
            "low": ["LOW_PRICE", "LOW"], "close": ["CLOSE_PRICE", "CLOSE"],
            "volume": ["TTL_TRD_QNTY", "TOTTRDQTY", "TOTALTRADEDQUANTITY"],
        }
    cols = {k: first_col(df, v) for k,v in aliases.items()}
    if any(v is None for v in cols.values()):
        raise ValueError(f"Unrecognized {source} columns: {list(df.columns)[:30]}")
    out = pd.DataFrame({
        "date": pd.to_datetime(df[cols["date"]], errors="coerce", dayfirst=True).dt.strftime("%Y-%m-%d"),
        "symbol": df[cols["symbol"]].astype(str).str.strip().str.upper(),
        "series": df[cols["series"]].astype(str).str.strip().str.upper(),
        "open": pd.to_numeric(df[cols["open"]], errors="coerce"),
        "high": pd.to_numeric(df[cols["high"]], errors="coerce"),
        "low": pd.to_numeric(df[cols["low"]], errors="coerce"),
        "close": pd.to_numeric(df[cols["close"]], errors="coerce"),
        "volume": pd.to_numeric(df[cols["volume"]], errors="coerce"),
    })
    out = out[(out.series == "EQ") & out.symbol.str.match(r"^[A-Z0-9&._-]+$")]
    out = out.dropna(subset=["date","open","high","low","close","volume"])
    out = out[(out.open>0)&(out.close>0)&(out.high>=out[["open","close","low"]].max(axis=1))&(out.low<=out[["open","close"]].min(axis=1))]
    out["source"] = source
    out["source_date"] = day.isoformat()
    return out

def fetch_bhav(s, day):
    d = day.strftime("%d%m%Y")
    try:
        raw = get_bytes(s, NSE_FULL.format(d=d))
        return parse_nse(raw, day, "FULL_BHAVCOPY")
    except Exception as full_err:
        ymd = day.strftime("%Y%m%d")
        try:
            raw = get_bytes(s, NSE_UDIFF.format(d=ymd))
            return parse_nse(raw, day, "UDIFF")
        except Exception as udiff_err:
            month = day.strftime("%b").upper()
            try:
                raw = get_bytes(s, NSE_LEGACY.format(year=day.year, month=month, day=day.strftime("%d")))
                return parse_nse(raw, day, "LEGACY")
            except Exception as legacy_err:
                raise RuntimeError(f"full={full_err}; udiff={udiff_err}; legacy={legacy_err}")

def parse_indices(raw, day):
    df = norm_cols(pd.read_csv(io.BytesIO(raw)))
    name = first_col(df, ["INDEX NAME", "INDEXNAME"])
    close = first_col(df, ["CLOSING INDEX VALUE", "CLOSE"])
    if not name or not close: raise ValueError(f"Unrecognized index columns: {list(df.columns)[:20]}")
    out = pd.DataFrame({"date": day.isoformat(),
                        "index": df[name].astype(str).str.strip().str.upper(),
                        "close": pd.to_numeric(df[close], errors="coerce")})
    return out.dropna(subset=["close"]).query("close > 0")

def download_fred(s, series, start, end, outdir, diagnostics=None):
    url=f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}&cosd={start}&coed={end}"
    key=next(k for k,v in FRED.items() if v==series)
    try:
        raw=get_bytes(s,url); df=pd.read_csv(io.BytesIO(raw))
        if len(df.columns)<2: raise ValueError("FRED response has fewer than two columns")
        df=df.iloc[:,:2].copy(); df.columns=["date",series.lower()]
        df[series.lower()]=pd.to_numeric(df[series.lower()],errors="coerce")
        df["date"]=pd.to_datetime(df.date,errors="coerce").dt.strftime("%Y-%m-%d")
        df=df.dropna(subset=["date",series.lower()])
        if df.empty: raise ValueError("FRED response contained no valid dated numeric observations")
        df.to_csv(outdir/f"fred_{series.lower()}.csv",index=False)
        if diagnostics is not None: diagnostics.append({"series":series,"key":key,"status":"FETCHED","rows":len(df),"url":url})
        return df.rename(columns={series.lower():key})
    except Exception as exc:
        if diagnostics is not None: diagnostics.append({"series":series,"key":key,"status":"FAILED","error_class":type(exc).__name__,"error":str(exc)[:240],"url":url})
        return pd.DataFrame(columns=["date",key])

def make_features(df, market, macro):
    x = df.sort_values("date").copy()
    x["ret1"] = x.close.pct_change()
    for n in (5,20,60):
        x[f"ret{n}"] = x.close.pct_change(n)
    x["ma20_gap"] = x.close / x.close.rolling(20).mean() - 1
    x["ma50_gap"] = x.close / x.close.rolling(50).mean() - 1
    x["vol20"] = x.ret1.rolling(20).std()
    if "volume" in x:
        x["volume_z20"] = (x.volume-x.volume.rolling(20).mean())/x.volume.rolling(20).std()
    x = x.merge(market, on="date", how="left")
    x = x.merge(macro, on="date", how="left")
    for c in ("usd_inr","brent","sp500","vix_us","nifty50"):
        if c in x:
            x[f"{c}_chg"] = x[c].pct_change()
    for name in ("nifty50_chg","usd_inr_chg","brent_chg","sp500_chg","vix_us_chg"):
        if name not in x: x[name] = np.nan
    return x.replace([np.inf,-np.inf],np.nan).sort_values("date").ffill()



def chronological_holdout_folds(dates, horizon, cutoff="2025-01-01", block_size=60):
    """Expanding folds with date-gated holdout origins and horizon purge."""
    values = pd.to_datetime(pd.Series(dates), errors="coerce").reset_index(drop=True)
    first = next((i for i, value in enumerate(values) if pd.notna(value) and value >= pd.Timestamp(cutoff)), None)
    if first is None: return []
    folds=[]; start=first
    while start < len(values)-horizon:
        test_idx=list(range(start,min(start+block_size,len(values)-horizon),horizon))
        train_end=start-horizon
        if test_idx and train_end>0:
            folds.append({"train_end_exclusive":train_end,"test_indices":test_idx,
                          "test_start":values.iloc[test_idx[0]].strftime("%Y-%m-%d"),
                          "test_end":values.iloc[test_idx[-1]].strftime("%Y-%m-%d")})
        start += block_size
    return folds

def score_series(df, label, group, out_rows):
    # Keep research-only model dependencies lazy so ingestion/parser tests can
    # run with lightweight open-source data dependencies alone.
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression, Ridge
    from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, HistGradientBoostingClassifier, HistGradientBoostingRegressor
    from sklearn.metrics import mean_absolute_error, mean_squared_error, accuracy_score, brier_score_loss
    from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor, GradientBoostingClassifier, GradientBoostingRegressor
    df = df.sort_values("date").reset_index(drop=True)
    if len(df) < 145: return
    features = ["ret1","ret5","ret20","ret60","ma20_gap","ma50_gap","vol20",
                "nifty50_chg","usd_inr_chg","brent_chg","sp500_chg","vix_us_chg"]
    if "volume_z20" in df: features.append("volume_z20")
    features = [c for c in features if c in df.columns and df[c].notna().mean() >= .20]
    if len(features) < 4: return
    for horizon in (5,21):
        work = df.copy()
        work["target"] = work.close.shift(-horizon)/work.close-1
        work["up"] = (work.target > 0).astype(int)
        work = work.dropna(subset=features+["target"])
        if len(work) < 130: continue
        # The untouched evaluation period starts on 2025-01-01.
        work["date"] = pd.to_datetime(work["date"], errors="coerce")
        folds = chronological_holdout_folds(work["date"], horizon, cutoff="2025-01-01", block_size=60)
        n = len(work)
        model_specs = {
            "MI_LOGISTIC_RIDGE": ("linear", None),
            "RANDOM_FOREST": ("forest", None),
            "HIST_GRADIENT_BOOSTING": ("hgb", None),
            "ARIMA_1_0_0": ("arima", None),
            "EXTRA_TREES": ("extra_trees", None),
            "GRADIENT_BOOSTING": ("gradient_boosting", None),
            "XGBOOST": ("xgboost", None),
            "LIGHTGBM": ("lightgbm", None),
            "CATBOOST": ("catboost", None),
            "AUTO_ARIMA": ("auto_arima", None),
            "AUTO_ETS": ("auto_ets", None),
            "THETA": ("theta", None),
            "GARCH": ("garch", None),
            "EGARCH": ("egarch", None),
        }
        technical_cols = [c for c in features if c not in {"nifty50_chg","usd_inr_chg","brent_chg","sp500_chg","vix_us_chg"}]
        market_cols = [c for c in features if c in {"ret1","ret5","ret20","ret60","ma20_gap","ma50_gap","vol20","volume_z20","nifty50_chg"}]
        macro_cols = [c for c in features if c in {"usd_inr_chg","brent_chg","sp500_chg","vix_us_chg"}]
        factor_sets = {"TECHNICAL_ONLY": technical_cols}
        if market_cols:
            factor_sets["TECHNICAL_PLUS_MARKET"] = market_cols
        if macro_cols:
            factor_sets["TECHNICAL_PLUS_MARKET_AND_MACRO"] = features
        for factor_set, cols in factor_sets.items():
            for model_name, (kind, _) in model_specs.items():
                preds, probs, actuals = [], [], []
                probability_method = "MODEL_CLASSIFIER" if kind in ("linear","forest","hgb","extra_trees","gradient_boosting","xgboost","lightgbm","catboost") else "NOT_APPLICABLE"
                for fold in folds:
                    start = fold["test_indices"][0]
                    train = work.iloc[:fold["train_end_exclusive"]].copy()
                    test_idx = fold["test_indices"]
                    if len(train)<80 or len(test_idx)<3: continue
                    Xtr, Xte = train[cols], work.iloc[test_idx][cols]
                    ytr, yte = train.target.values, work.iloc[test_idx].target.values
                    p_up = None
                    try:
                        if kind == "linear":
                            clf = make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(max_iter=1000,class_weight="balanced"))
                            reg = make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),Ridge(alpha=10))
                            clf.fit(Xtr,train.up); reg.fit(Xtr,ytr)
                            p_up = clf.predict_proba(Xte)[:,list(clf.classes_).index(1)]
                            pred = reg.predict(Xte)
                        elif kind == "forest":
                            clf = make_pipeline(SimpleImputer(strategy="median"),RandomForestClassifier(n_estimators=100,min_samples_leaf=5,max_features="sqrt",class_weight="balanced",random_state=17,n_jobs=1))
                            reg = make_pipeline(SimpleImputer(strategy="median"),RandomForestRegressor(n_estimators=100,min_samples_leaf=5,max_features="sqrt",random_state=17,n_jobs=1))
                            clf.fit(Xtr,train.up); reg.fit(Xtr,ytr)
                            p_up = clf.predict_proba(Xte)[:,list(clf.classes_).index(1)]
                            pred = reg.predict(Xte)
                        elif kind == "hgb":
                            clf = make_pipeline(SimpleImputer(strategy="median"),HistGradientBoostingClassifier(max_iter=80,max_leaf_nodes=7,l2_regularization=2,random_state=17))
                            reg = make_pipeline(SimpleImputer(strategy="median"),HistGradientBoostingRegressor(max_iter=80,max_leaf_nodes=7,l2_regularization=2,random_state=17))
                            clf.fit(Xtr,train.up); reg.fit(Xtr,ytr)
                            p_up = clf.predict_proba(Xte)[:,list(clf.classes_).index(1)]
                            pred = reg.predict(Xte)
                        elif kind == "extra_trees":
                            clf = make_pipeline(SimpleImputer(strategy="median"), ExtraTreesClassifier(n_estimators=180,min_samples_leaf=4,max_features="sqrt",class_weight="balanced",random_state=17,n_jobs=1))
                            reg = make_pipeline(SimpleImputer(strategy="median"), ExtraTreesRegressor(n_estimators=180,min_samples_leaf=4,max_features="sqrt",random_state=17,n_jobs=1))
                            clf.fit(Xtr,train.up); reg.fit(Xtr,ytr)
                            p_up = clf.predict_proba(Xte)[:,list(clf.classes_).index(1)]; pred = reg.predict(Xte)
                        elif kind == "gradient_boosting":
                            clf = make_pipeline(SimpleImputer(strategy="median"), GradientBoostingClassifier(n_estimators=100,max_depth=2,learning_rate=.03,random_state=17))
                            reg = make_pipeline(SimpleImputer(strategy="median"), GradientBoostingRegressor(n_estimators=100,max_depth=2,learning_rate=.03,loss="huber",random_state=17))
                            clf.fit(Xtr,train.up); reg.fit(Xtr,ytr)
                            p_up = clf.predict_proba(Xte)[:,list(clf.classes_).index(1)]; pred = reg.predict(Xte)
                        elif kind in ("xgboost","lightgbm","catboost"):
                            if kind == "xgboost":
                                from xgboost import XGBClassifier, XGBRegressor
                                clf=XGBClassifier(n_estimators=140,max_depth=3,learning_rate=.03,subsample=.8,colsample_bytree=.8,reg_lambda=5,eval_metric="logloss",random_state=17,n_jobs=1)
                                reg=XGBRegressor(n_estimators=140,max_depth=3,learning_rate=.03,subsample=.8,colsample_bytree=.8,reg_lambda=5,random_state=17,n_jobs=1)
                            elif kind == "lightgbm":
                                from lightgbm import LGBMClassifier, LGBMRegressor
                                clf=LGBMClassifier(n_estimators=140,max_depth=3,learning_rate=.03,num_leaves=7,verbosity=-1,random_state=17,n_jobs=1)
                                reg=LGBMRegressor(n_estimators=140,max_depth=3,learning_rate=.03,num_leaves=7,verbosity=-1,random_state=17,n_jobs=1)
                            else:
                                from catboost import CatBoostClassifier, CatBoostRegressor
                                clf=CatBoostClassifier(iterations=140,depth=4,learning_rate=.03,verbose=False,random_seed=17,thread_count=1,allow_writing_files=False)
                                reg=CatBoostRegressor(iterations=140,depth=4,learning_rate=.03,verbose=False,random_seed=17,thread_count=1,allow_writing_files=False,loss_function="RMSE")
                            imputer=SimpleImputer(strategy="median")
                            A=imputer.fit_transform(Xtr); B=imputer.transform(Xte)
                            clf.fit(A,train.up); reg.fit(A,ytr)
                            p_up=clf.predict_proba(B)[:,list(clf.classes_).index(1)]; pred=reg.predict(B)
                        elif kind in ("auto_arima","auto_ets","theta"):
                            from statsforecast import StatsForecast
                            from statsforecast.models import AutoARIMA, AutoETS, AutoTheta
                            model_cls={"auto_arima":AutoARIMA,"auto_ets":AutoETS,"theta":AutoTheta}[kind]
                            series=pd.DataFrame({"unique_id":"series","ds":pd.to_datetime(train.date),"y":train.close.astype(float)})
                            model=model_cls(season_length=5) if kind=="auto_ets" else model_cls()
                            sf=StatsForecast(models=[model],freq="B",n_jobs=1)
                            sf.fit(series)
                            fc=sf.predict(h=horizon)
                            forecast_col=[z for z in fc.columns if z not in ("unique_id","ds")][0]
                            terminal=float(fc[forecast_col].iloc[-1])
                            pred=np.repeat(terminal/float(train.close.iloc[-1])-1,len(test_idx))
                            p_up=None
                        elif kind in ("garch","egarch"):
                            from arch import arch_model
                            returns=100*np.log(train.close.astype(float)).diff().dropna()
                            vol_model=arch_model(returns,mean="AR",lags=1,vol="GARCH" if kind=="garch" else "EGARCH",p=1,o=0 if kind=="garch" else 1,q=1,dist="t",rescale=False)
                            fit=vol_model.fit(disp="off",show_warning=False)
                            fc=fit.forecast(horizon=horizon,reindex=False)
                            mu=float(fc.mean.iloc[-1].sum())/100.0
                            pred=np.repeat(float(np.expm1(mu)),len(test_idx))
                            p_up=None
                        else:
                            from statsmodels.tsa.ar_model import AutoReg
                            r = np.log(train.close).diff().dropna()
                            ar = AutoReg(r, lags=1, old_names=False).fit()
                            step = ar.predict(start=len(r), end=len(r)+horizon-1, dynamic=True)
                            pred = np.repeat(float(np.expm1(np.sum(step))), len(test_idx))
                            p_up = None
                        preds.extend(np.asarray(pred).tolist())
                        if p_up is not None: probs.extend(np.asarray(p_up).tolist())
                        actuals.extend(yte.tolist())
                    except Exception:
                        continue
                if len(actuals) < 10: continue
                a=np.asarray(actuals); p=np.asarray(preds); y=(a>0).astype(int)
                has_probabilities = probability_method == "MODEL_CLASSIFIER" and len(probs) == len(actuals)
                pr=np.clip(np.asarray(probs),1e-5,1-1e-5) if has_probabilities else None
                out_rows.append({
                    "universe":group,"series":label,"horizon_trading_days":horizon,
                    "factor_set":factor_set,"model":model_name,"n_oos":len(a),
                    "mae":float(mean_absolute_error(a,p)),
                    "rmse":float(mean_squared_error(a,p)**.5),
                    "forecast_sign_accuracy_pct":float(accuracy_score(y,p>=0)*100),
                    "probability_direction_accuracy_pct":float(accuracy_score(y,pr>=.5)*100) if has_probabilities else None,
                    "brier":float(brier_score_loss(y,pr)) if has_probabilities else None,
                    "mean_actual_return_pct":float(a.mean()*100),
                    "mean_predicted_return_pct":float(p.mean()*100),
                    "probability_method": probability_method if has_probabilities else "NOT_APPLICABLE",
                    "test_period_start":folds[0]["test_start"] if folds else None,
                    "test_period_end":folds[-1]["test_end"] if folds else None,
                    "holdout_fold_count":len(folds),
                    "note":"Expanding 2025+ holdout; horizon purge; costs not yet applied"
                })

def data_rights_approved():
    return os.getenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED", "false").lower() == "true"


def main():
    if not data_rights_approved():
        raise SystemExit("BLOCKED_DATA_RIGHTS_REVIEW: source terms are not approved; no external data collection attempted.")
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",default="2020-01-01")
    ap.add_argument("--end",default="2026-11-11")
    ap.add_argument("--out",default="artifacts")
    args=ap.parse_args()
    start,end=date.fromisoformat(args.start),date.fromisoformat(args.end)
    outdir=Path(args.out); outdir.mkdir(parents=True,exist_ok=True)
    s=session()
    bars_parts=[]; index_parts=[]; failures=[]
    day=start
    while day<=end:
        if day.weekday()<5:
            try:
                b=fetch_bhav(s,day)
                if not b.empty: bars_parts.append(b)
            except Exception as exc:
                failures.append({"date":day.isoformat(),"source":"NSE_BHAVCOPY","error":str(exc)[:500]})
            try:
                raw=get_bytes(s,NIFTY_SNAPSHOT.format(d=day.strftime("%d%m%Y")))
                ix=parse_indices(raw,day)
                if not ix.empty: index_parts.append(ix)
            except Exception as exc:
                failures.append({"date":day.isoformat(),"source":"NIFTY_INDICES","error":str(exc)[:500]})
            time.sleep(.12)
        day += timedelta(days=1)
    if not bars_parts:
        (outdir/"collection_failures.json").write_text(json.dumps(failures,indent=2))
        raise SystemExit("No NSE bhavcopy data collected; diagnostics saved.")
    bars=pd.concat(bars_parts,ignore_index=True).drop_duplicates(["symbol","date"],keep="last")
    indices=pd.concat(index_parts,ignore_index=True).drop_duplicates(["index","date"],keep="last") if index_parts else pd.DataFrame(columns=["date","index","close"])
    bars.to_csv(outdir/"nse_equity_bhavcopy.csv",index=False)
    indices.to_csv(outdir/"nifty_indices.csv",index=False)
    macro_parts=[]; macro_diagnostics=[]
    for key,series in FRED.items():
        d=download_fred(s,series,args.start,args.end,outdir,macro_diagnostics)
        macro_parts.append(d)
    macro=pd.DataFrame({"date":pd.date_range(start,end,freq="D").strftime("%Y-%m-%d")})
    for d in macro_parts:
        if not d.empty: macro=macro.merge(d,on="date",how="left")
    macro.to_csv(outdir/"macro_factors.csv",index=False)
    ixwide=indices.pivot(index="date",columns="index",values="close").reset_index() if not indices.empty else pd.DataFrame({"date":[]})
    if not ixwide.empty:
        n50=next((c for c in ixwide.columns if "NIFTY 50" in c),None)
        if n50: ixwide=ixwide.rename(columns={n50:"nifty50"})
        sector_cols=[c for c in ixwide.columns if any(k in c for k in SECTOR_KEYS)]
        for c in ["nifty50"]+sector_cols:
            if c in ixwide: ixwide[c+"_chg"]=ixwide[c].pct_change()
    else: sector_cols=[]
    market=ixwide[["date","nifty50"]].copy() if "nifty50" in ixwide else pd.DataFrame({"date":[],"nifty50":[]})
    macro_wide=macro.copy()
    # Rank winners using raw close only; split/bonus/dividend adjustments are not
    # applied, so this is a screening diagnostic and never a total-return claim.
    stock_stats=[]
    # Freeze the stock universe on 2024 median volume, before the 2025-2026 test period.
    ranking_bars = bars[(bars.date >= "2024-01-01") & (bars.date <= "2024-12-31")]
    for sym,g in ranking_bars.groupby("symbol"):
        g=g.sort_values("date")
        if len(g)>=120:
            stock_stats.append({"symbol":sym,"observations":len(g),
                "median_volume_2024":float(g.volume.median())})
    stats=pd.DataFrame(stock_stats)
    eligible=stats[stats.median_volume_2024>=10000]
    top=eligible.sort_values("median_volume_2024",ascending=False).head(5)
    top.to_csv(outdir/"top_five_2024_liquidity_universe.csv",index=False)
    results=[]
    for _,r in top.iterrows():
        g=bars[bars.symbol==r.symbol][["date","open","high","low","close","volume"]].copy()
        f=make_features(g,market,macro_wide)
        score_series(f,str(r.symbol),"TOP_FIVE_STOCKS",results)
    if not indices.empty:
        for ix in indices["index"].dropna().unique():
            if ix=="NIFTY 50" or any(k in ix for k in SECTOR_KEYS):
                g=indices[indices["index"]==ix][["date","close"]].sort_values("date")
                f=make_features(g,market,macro_wide)
                score_series(f,str(ix),"MARKET_AND_SECTORS",results)
    scorecard=pd.DataFrame(results)
    scorecard.to_csv(outdir/"model_factor_scorecard.csv",index=False)
    implemented=["MI_LOGISTIC_RIDGE","RANDOM_FOREST","HIST_GRADIENT_BOOSTING","ARIMA_1_0_0","EXTRA_TREES","GRADIENT_BOOSTING","XGBOOST","LIGHTGBM","CATBOOST","AUTO_ARIMA","AUTO_ETS","THETA","GARCH","EGARCH"]
    model_status=[]
    scored=set(scorecard["model"].unique()) if not scorecard.empty else set()
    for model in implemented:
        model_status.append({"model":model,"status":"SCORED" if model in scored else "IMPLEMENTED_NO_VALID_SCORE",
                             "scorecard_rows":int((scorecard["model"]==model).sum()) if not scorecard.empty else 0})
    blocked={"HAR_RV":"Intraday realized-volatility data is not yet ingested; EOD proxy must not be mislabeled as true HAR-RV.",
             "N_BEATS":"NeuralForecast training is not installed in this reproducible CPU run.",
             "N_HITS":"NeuralForecast training is not installed in this reproducible CPU run.",
             "TFT":"NeuralForecast training is not installed in this reproducible CPU run.",
             "TCN":"NeuralForecast training is not installed in this reproducible CPU run.",
             "CHRONOS_3":"Executed separately by the free local advanced-forecast runner; not part of this baseline runner.",
             "TIMESFM_3":"EXCLUDED: pretrained TimesFM 3.0 license is non-commercial/non-production; not used by MarketIntel.",
             "TIMEGPT_2_1":"EXCLUDED: hosted paid inference is prohibited by the zero-purchase operating policy."}
    for model,reason in blocked.items():
        model_status.append({"model":model,"status":"BLOCKED_NOT_EXECUTED","scorecard_rows":0,"reason":reason})
    pd.DataFrame(model_status).to_csv(outdir/"model_execution_status.csv",index=False)
    coverage={
        "status":"COLLECTED_WITH_GAPS" if failures else "COLLECTED",
        "data_usage_scope":"INTERNAL_PERSONAL_RESEARCH_ONLY",
        "data_rights":{
            "source":"Official NSE EOD bhavcopy and public Nifty index history",
            "redistribution":"NOT_PERMITTED_WITHOUT_EXCHANGE_PERMISSION",
            "commercial_use":"NOT_CLEARED; obtain the applicable exchange permission/licence before any commercial use",
            "secondary_dataset_candidate":"TejHQ/indian-markets is free for personal/research use; its MIT licence covers code only, not exchange-derived data. Not used as an operational production feed.",
            "paid_api_use":"NONE",
            "source_access_does_not_grant_data_redistribution_rights":True
        },
        "period":{"start":args.start,"end":args.end},
        "holdout_period":{"start":"2025-01-01","expected_end":"2026-11-11","observed_start":str(bars.loc[bars.date >= "2025-01-01","date"].min()) if (bars.date >= "2025-01-01").any() else None,"observed_end":str(bars.loc[bars.date >= "2025-01-01","date"].max()) if (bars.date >= "2025-01-01").any() else None,"complete_to_expected_end":bool((bars.date >= "2025-01-01").any() and bars.loc[bars.date >= "2025-01-01","date"].max() >= "2026-11-11")},
        "nse_rows":len(bars),"nse_symbols":int(bars.symbol.nunique()),
        "index_rows":len(indices),"indices":sorted(indices["index"].dropna().unique().tolist()) if not indices.empty else [],
        "macro_series":[c for c in macro.columns[1:] if macro[c].notna().any()],
        "macro_diagnostics":macro_diagnostics,
        "top_five_count":len(top),"universe_selection":"Top five by 2024 median volume; no 2026 return ranking.","scorecard_rows":len(results),
        "failures":failures[:1000],
        "available_factor_groups":["price_volume"] + (["market_sector"] if not indices.empty else []) + (["global_macro"] if any(macro[c].notna().any() for c in macro.columns[1:]) else []),
        "macro_series_status": {item["series"]: item["status"] for item in macro_diagnostics},
        "not_available_or_not_yet_point_in_time":["FII_DII_historical_flows","company_fundamentals_vintage","company_filings_event_timestamps","derivatives_OI_PCR_IV","historical_sector_constituent_mapping","split_dividend_total_return_adjustments","intraday_order_book"],
        "model_candidates":{"implemented_candidates":implemented,"scored_candidates":sorted(scored),"blocked_not_executed":blocked,"execution_status_file":"model_execution_status.csv","scoring_rule":"A candidate is marked SCORED only when at least one valid out-of-sample scorecard row exists."},
        "limitations":["NSE bhavcopy is EOD and raw prices are not adjusted for corporate actions.",
                       "The 2024 liquidity universe is frozen before the 2025-2026 test period; survivorship and symbol-change completeness still require ISIN-level validation.",
                       "FRED macro series are secondary/official US Federal Reserve Economic Data, not RBI vintage data.",
                       "This first run compares research baselines; it does not authorize production decisions.",
                       "Long-horizon 252-session labels are not matured in the 2026 test period; this run is limited to 5/21-session horizons."],
        "source_urls":{"nse":"https://www.nseindia.com/all-reports","nifty_indices":"https://www.niftyindices.com/reports/historical-data","fred":"https://fred.stlouisfed.org/"},
    }
    (outdir/"coverage.json").write_text(json.dumps(coverage,indent=2))
    (outdir/"collection_failures.json").write_text(json.dumps(failures,indent=2))
    print(json.dumps({k:v for k,v in coverage.items() if k!="failures"},indent=2))
    if len(bars)<1000: raise SystemExit("Collected NSE dataset is too small for the requested tournament.")

if __name__=="__main__": main()
