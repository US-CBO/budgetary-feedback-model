# Purpose: This code imports data and formats it for the BFM
import numpy as np
import pandas as pd
from pathlib import Path
import time
import yaml
from collections import namedtuple

# ===========================================================================
#                         Configuration Loading
# ===========================================================================
def load_config(config_path="config/config.yaml"):
    cfg_path = Path(__file__).parent.parent / config_path
    with open(cfg_path, "r") as f:
        return yaml.safe_load(f)


def resolve_paths(spec):
    base_dir = Path(__file__).parent.parent
    input_dir = base_dir / spec["input_dir"]
    input_paths = {
        key: input_dir / f"{filename}.csv"
        for key, filename in spec["input_files"].items()
    }
    output_dir = base_dir / spec["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)
    Paths = namedtuple("Paths", ["base_dir", "input_paths", "output_dir"])
    return Paths(base_dir, input_paths, output_dir)


def build_date_indexes(start_year, n_project, n_lags):
    end_year = start_year + n_project
    n_periods = n_project + n_lags + 1
    start_index = np.int64(n_lags)

    cy = pd.date_range(str(start_year - n_lags), periods=n_periods, freq="A")
    fy = pd.date_range(str(start_year - n_lags), periods=n_periods, freq="A-SEP")
    years = list(fy.year)[start_index:]

    DateIndexes = namedtuple(
        "DateIndexes", ["end_year", "n_periods", "start_index", "cy", "fy", "years"]
    )
    return DateIndexes(end_year, n_periods, start_index, cy, fy, years)


def initialize_bfm(config_path="config/config.yaml"):
    config = load_config(config_path)
    spec = config["spec"]
    paths = resolve_paths(spec)
    date_ix = build_date_indexes(
        int(spec["start_year"]), int(spec["n_project"]), int(spec["n_lags"])
    )

    BFMSetup = namedtuple(
        "BFMSetup",
        [
            "output_name",
            "start_index",
            "start_year",
            "end_year",
            "n_lags",
            "cy",
            "fy",
            "n_periods",
            "input_paths",
            "output_dir",
            "years",
            "toggle_net_int_opt",
            "toggle_disc_on",
            "toggle_conv_deficit",
            "n_hist_output",
        ],
    )

    return BFMSetup(
        output_name=spec["output_name"],
        start_index=date_ix.start_index,
        start_year=int(spec["start_year"]),
        end_year=date_ix.end_year,
        n_lags=int(spec["n_lags"]),
        cy=date_ix.cy,
        fy=date_ix.fy,
        n_periods=date_ix.n_periods,
        input_paths=paths.input_paths,
        output_dir=paths.output_dir,
        years=date_ix.years,
        toggle_net_int_opt=int(spec["toggle_net_int_opt"]),
        toggle_disc_on=int(spec["toggle_disc_on"]),
        toggle_conv_deficit=int(spec["toggle_conv_deficit"]),
        n_hist_output=int(spec["n_hist_output"]),
    )


# ===========================================================================
#                         Import Model Parameters
# ===========================================================================
def build_params(n_periods, n_lags, input_paths, toggle_conv_deficit, fy):
    param_dict = {}

    conv_deficit = np.zeros(n_periods)
    if toggle_conv_deficit == 1:
        conv = pd.read_csv(input_paths["conv_deficit"])["conv_deficit"].to_numpy()
        conv_deficit[n_lags : n_lags + len(conv)] = conv
    param_dict["conv_deficit"] = conv_deficit

    p = pd.read_csv(input_paths["parameters"])
    p.columns = [str(c).strip() for c in p.columns]
    p["Parameter"] = p["Parameter"].astype(str).str.strip()

    for _, row in p.iterrows():
        name = row["Parameter"]
        param_dict[name] = float(row["Value"])

    return pd.DataFrame(param_dict, index=fy)

    # ===========================================================================
    #                      Create Model Objects
    # ===========================================================================


def initialize_results_objects(all_alt_cy, all_alt_fy, alt_name):
    outlays_cy = {}
    outlays_fy = {}
    rel_cy = {}
    rel_fy = {}
    revenues_cy = {}
    revenues_fy = {}
    surplus_debt_fy = {}
    dynamic_score_fy = {}
    alt_cy = pd.DataFrame.from_dict(all_alt_cy[alt_name])
    alt_fy = pd.DataFrame.from_dict(all_alt_fy[alt_name])

    return (
        outlays_cy,
        outlays_fy,
        rel_cy,
        rel_fy,
        revenues_cy,
        revenues_fy,
        surplus_debt_fy,
        dynamic_score_fy,
        alt_cy,
        alt_fy,
    )

    # ===========================================================================
    #                         Main Data Import
    # ===========================================================================


def get_data(
    output_name,
    start_index,
    n_lags,
    cy,
    fy,
    n_periods,
    input_paths,
    toggle_conv_deficit,
):
    start_time = time.time()
    params = build_params(n_periods, n_lags, input_paths, toggle_conv_deficit, fy)

    # -----------------------Import Budget Baseline-------------------------------------
    budget_base = pd.read_csv(input_paths["budget_baseline"], thousands=",")
    budget_base["date"] = pd.to_datetime(budget_base["date"], format="%m/%d/%Y")
    budget_base = budget_base.dropna(subset=["date"])
    budget_base.index = (
        pd.DatetimeIndex(
            pd.to_datetime(
                budget_base["date"].dt.year.astype(int).astype(str) + "-09-30"
            )
        )
        .to_period("A-SEP")
        .to_timestamp("A-SEP")
    )
    budget_base.drop(columns=["date"], inplace=True)
    budget_base.columns = [c.strip() for c in budget_base.columns]
    budget_base = budget_base.reindex(fy)

    print(
        " ======================================================================================"
    )
    print(
        "                               Budget Baseline Imported                               "
    )
    print(
        " --------------------------------------------------------------------------------------"
    )

    # -----------------------Import Effective Rules of Thumb------------------------------
    raw_thumbs = pd.read_csv(input_paths["rules_of_thumb"])
    raw_thumbs["date"] = pd.to_datetime(raw_thumbs["date"], format="%m/%d/%Y")
    raw_thumbs = raw_thumbs.dropna(subset=["date"])
    raw_thumbs.index = (
        pd.DatetimeIndex(
            pd.to_datetime(
                raw_thumbs["date"].dt.year.astype(int).astype(str) + "-09-30"
            )
        )
        .to_period("A-SEP")
        .to_timestamp("A-SEP")
    )
    raw_thumbs.drop(columns=["date"], inplace=True)
    raw_thumbs.columns = [c.upper().strip() for c in raw_thumbs.columns]
    raw_thumbs = raw_thumbs.reindex(fy)

    print(
        "                          Effective Rules of Thumb Imported                           "
    )
    print(
        " --------------------------------------------------------------------------------------"
    )

    # Concatenate the effective thumbs with the parameters from the parameters dictionary
    thumbs = pd.merge(left=raw_thumbs, right=params, left_index=True, right_index=True)

    # -----------------------Import Economic Baseline-------------------------------------
    base_q = pd.read_csv(input_paths["econ_baseline"])
    base_q["date"] = pd.to_datetime(base_q["date"], format="%m/%d/%Y")
    base_q.columns = [c.lower() for c in base_q.columns]
    base_q = base_q.set_index("date").sort_index()
    base_q = {k.lower(): v for k, v in base_q.items()}
    base_q = pd.DataFrame(base_q)
    qrt = base_q.index

    base_cy = base_q.resample("A").mean()
    base_fy = base_q.resample("A-SEP").mean()
    base_q2 = base_q.resample("A-JUN").last()
    base_q3 = base_q.resample("A-SEP").last()
    period_q2 = base_q2.index
    period_q3 = base_q3.index

    base_cy["cpiw_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["cpiu_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["lswp_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["cpiunfood_q2"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["cpiusfood_q2"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["cpiw_q3"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_cy["cpiw_nsa_q3"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    base_fy["cpiw_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["cpiu_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["lswp_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["debt"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["debttogdp"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["qgdp_growth"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["cpiu_infl"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["pcepi_infl"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["core_pcepi_infl"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["ind_rev"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["payroll_rev"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["corp_rev"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["other_rev"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["revenues"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["mandatory"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["discretionary"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["prim_out"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["net_int"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["outlays"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["surp"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["prim_surp"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["surp_ratio"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["prim_surp_ratio"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    base_fy["net_int_ratio"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    for t in range(1, n_periods):
        base_cy["cpiw_pcy"][cy[t]] = (
            base_cy["cpiw"][cy[t]] / base_cy["cpiw"][cy[t - 1]] - 1
        )
        base_cy["cpiu_pcy"][cy[t]] = (
            base_cy["cpiu"][cy[t]] / base_cy["cpiu"][cy[t - 1]] - 1
        )
        base_cy["lswp_pcy"][cy[t]] = (
            base_cy["lswp"][cy[t]] / base_cy["lswp"][cy[t - 1]] - 1
        )
        base_cy["cpiunfood_q2"][cy[t]] = base_q2["cpiunfood"][period_q2[t]].copy()
        base_cy["cpiusfood_q2"][cy[t]] = base_q2["cpiusfood"][period_q2[t]].copy()
        base_cy["cpiw_q3"][cy[t]] = base_q3["cpiw"][period_q3[t]].copy()
        base_cy["cpiw_nsa_q3"][cy[t]] = base_q3["cpiw_nsa"][period_q3[t]].copy()
        base_fy["cpiw_pcy"][fy[t]] = (
            base_fy["cpiw"][fy[t]] / base_fy["cpiw"][fy[t - 1]] - 1
        )
        base_fy["cpiu_pcy"][fy[t]] = (
            base_fy["cpiu"][fy[t]] / base_fy["cpiu"][fy[t - 1]] - 1
        )
        base_fy["lswp_pcy"][fy[t]] = (
            base_fy["lswp"][fy[t]] / base_fy["lswp"][fy[t - 1]] - 1
        )
        base_fy["qgdp_growth"][fy[t]] = (
            base_fy["qgdp"][fy[t]] / base_fy["qgdp"][fy[t - 1]] - 1
        ) * 100
        base_fy["cpiu_infl"][fy[t]] = (
            base_fy["cpiu"][fy[t]] / base_fy["cpiu"][fy[t - 1]] - 1
        ) * 100
        base_fy["pcepi_infl"][fy[t]] = (
            base_fy["pc"][fy[t]] / base_fy["pc"][fy[t - 1]] - 1
        ) * 100
        base_fy["core_pcepi_infl"][fy[t]] = (
            base_fy["pccore"][fy[t]] / base_fy["pccore"][fy[t - 1]] - 1
        ) * 100
    for t in range(start_index - 1, n_periods):
        base_fy["debt"][fy[t]] = budget_base["Debt held by the public"][fy[t]]
        base_fy["debttogdp"][fy[t]] = 100 * (
            base_fy["debt"][fy[t]] / base_fy["gdp"][fy[t]]
        )
        base_fy["ind_rev"][fy[t]] = budget_base["Individual income taxes"][fy[t]]
        base_fy["payroll_rev"][fy[t]] = budget_base["Payroll taxes"][fy[t]]
        base_fy["corp_rev"][fy[t]] = budget_base["Corporate income taxes"][fy[t]]
        base_fy["other_rev"][fy[t]] = budget_base["Other revenues"][fy[t]]
        base_fy["revenues"][fy[t]] = (
            base_fy["ind_rev"][fy[t]]
            + base_fy["payroll_rev"][fy[t]]
            + base_fy["corp_rev"][fy[t]]
            + base_fy["other_rev"][fy[t]]
        )
        base_fy["mandatory"][fy[t]] = budget_base["Mandatory outlays"][fy[t]]
        base_fy["discretionary"][fy[t]] = budget_base["Discretionary outlays"][fy[t]]
        base_fy["prim_out"][fy[t]] = (
            base_fy["mandatory"][fy[t]] + base_fy["discretionary"][fy[t]]
        )
        base_fy["net_int"][fy[t]] = budget_base["Net interest outlays"][fy[t]]
        base_fy["outlays"][fy[t]] = (
            base_fy["prim_out"][fy[t]] + base_fy["net_int"][fy[t]]
        )
        base_fy["surp"][fy[t]] = (
            base_fy["revenues"][fy[t]]
            - base_fy["prim_out"][fy[t]]
            - base_fy["net_int"][fy[t]]
        )
        base_fy["prim_surp"][fy[t]] = (
            base_fy["revenues"][fy[t]] - base_fy["prim_out"][fy[t]]
        )
        base_fy["surp_ratio"][fy[t]] = (
            100 * base_fy["surp"][fy[t]] / base_fy["gdp"][fy[t]]
        )
        base_fy["prim_surp_ratio"][fy[t]] = (
            100 * base_fy["prim_surp"][fy[t]] / base_fy["gdp"][fy[t]]
        )
        base_fy["net_int_ratio"][fy[t]] = (
            100 * base_fy["net_int"][fy[t]] / base_fy["gdp"][fy[t]]
        )

    base_end_time = time.time()
    print(
        "                       Economic Baseline Imported and Annualized                       "
    )
    print(
        " --------------------------------------------------------------------------------------"
    )

    # -----------------------Import Alternative Economics-------------------------------------
    alt_q = {}
    all_alt_cy = {}
    all_alt_fy = {}
    all_alt_q2 = {}
    all_alt_q3 = {}

    alt_name = f"{output_name}_alternative_economics"

    alt_q[alt_name] = pd.read_csv(input_paths["alternative_economics"])
    alt_q[alt_name]["date"] = pd.to_datetime(alt_q[alt_name]["date"], format="%m/%d/%Y")
    alt_q[alt_name].columns = [c.lower() for c in alt_q[alt_name].columns]
    alt_q[alt_name] = alt_q[alt_name].set_index("date").sort_index()
    qrt = alt_q[alt_name].index

    all_alt_cy[alt_name] = alt_q[alt_name].resample("A").mean()
    all_alt_fy[alt_name] = alt_q[alt_name].resample("A-SEP").mean()
    all_alt_q2[alt_name] = alt_q[alt_name].resample("A-JUN").last()
    all_alt_q3[alt_name] = alt_q[alt_name].resample("A-SEP").last()
    period_q2 = all_alt_q2[alt_name].index
    period_q3 = all_alt_q3[alt_name].index

    all_alt_cy[alt_name]["cpiw_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["cpiu_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["lswp_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["cpiunfood_q2"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["cpiusfood_q2"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["cpiw_q3"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_cy[alt_name]["cpiw_nsa_q3"] = pd.DataFrame(np.zeros((n_periods)), index=cy)
    all_alt_fy[alt_name]["cpiw_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    all_alt_fy[alt_name]["cpiu_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)
    all_alt_fy[alt_name]["lswp_pcy"] = pd.DataFrame(np.zeros((n_periods)), index=fy)

    for t in range(1, n_periods):
        all_alt_cy[alt_name]["cpiw_pcy"][cy[t]] = (
            all_alt_cy[alt_name]["cpiw"][cy[t]]
            / all_alt_cy[alt_name]["cpiw"][cy[t - 1]]
            - 1
        )
        all_alt_cy[alt_name]["cpiu_pcy"][cy[t]] = (
            all_alt_cy[alt_name]["cpiu"][cy[t]]
            / all_alt_cy[alt_name]["cpiu"][cy[t - 1]]
            - 1
        )
        all_alt_cy[alt_name]["lswp_pcy"][cy[t]] = (
            all_alt_cy[alt_name]["lswp"][cy[t]]
            / all_alt_cy[alt_name]["lswp"][cy[t - 1]]
            - 1
        )
        all_alt_cy[alt_name]["cpiunfood_q2"][cy[t]] = all_alt_q2[alt_name]["cpiunfood"][
            period_q2[t]
        ].copy()
        all_alt_cy[alt_name]["cpiusfood_q2"][cy[t]] = all_alt_q2[alt_name]["cpiusfood"][
            period_q2[t]
        ].copy()
        all_alt_cy[alt_name]["cpiw_q3"][cy[t]] = all_alt_q3[alt_name]["cpiw"][
            period_q3[t]
        ].copy()
        all_alt_cy[alt_name]["cpiw_nsa_q3"][cy[t]] = all_alt_q3[alt_name]["cpiw_nsa"][
            period_q3[t]
        ].copy()
        all_alt_fy[alt_name]["cpiw_pcy"][fy[t]] = (
            all_alt_fy[alt_name]["cpiw"][fy[t]]
            / all_alt_fy[alt_name]["cpiw"][fy[t - 1]]
            - 1
        )
        all_alt_fy[alt_name]["cpiu_pcy"][fy[t]] = (
            all_alt_fy[alt_name]["cpiu"][fy[t]]
            / all_alt_fy[alt_name]["cpiu"][fy[t - 1]]
            - 1
        )
        all_alt_fy[alt_name]["lswp_pcy"][fy[t]] = (
            all_alt_fy[alt_name]["lswp"][fy[t]]
            / all_alt_fy[alt_name]["lswp"][fy[t - 1]]
            - 1
        )

    print(
        "                Alternative Economic Simulation Imported and Annualized                "
    )
    print(
        " --------------------------------------------------------------------------------------"
    )

    end_time = time.time()
    print(
        "                    Total Elapsed Time to Import Data =",
        round(end_time - start_time, 2),
        "seconds",
    )
    print(
        " ======================================================================================"
    )

    return (
        thumbs,
        base_q,
        alt_q,
        base_cy,
        base_fy,
        all_alt_cy,
        all_alt_fy,
        alt_name,
        qrt,
    )
