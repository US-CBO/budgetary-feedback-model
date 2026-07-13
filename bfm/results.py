# Purpose: This code contains the fixed parameters of the BFM model
import numpy as np
import pandas as pd

# The following function is used to store the results into the data frames which will be collected in the tables.
def total_outlays_and_sum_stats(
    thumbs, base_fy, alt_fy, fy, start_index, outlays_fy, revenues_fy
):
    num_periods = len(fy)
    surplus_debt_fy = pd.DataFrame([], index=fy)

    # ===========================================================================
    #                             Total Outlays
    # ===========================================================================
    # Change in TOTAL outlays (FY,Bil.$)
    outlays_fy["delta_tot_outlays_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_tot_outlays_fy"][fy[t]] = (
            outlays_fy["delta_prim_outlays_fy"][fy[t]]
            + outlays_fy["delta_int_fy"][fy[t]]
        )

    # Change in OFF budget outlays
    outlays_fy["delta_tot_outlays_off_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_tot_outlays_off_fy"][fy[t]] = (
            outlays_fy["delta_ss_cola_fy"][fy[t]]
            + outlays_fy["delta_ss_wages_fy"][fy[t]]
        )

    # Change in ON budget outlays
    outlays_fy["delta_tot_outlays_on_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_tot_outlays_on_fy"][fy[t]] = (
            outlays_fy["delta_tot_outlays_fy"][fy[t]]
            - outlays_fy["delta_tot_outlays_off_fy"][fy[t]]
        )

    # ===========================================================================
    #                             Total Surplus
    # ===========================================================================
    # Change in total surplus from conventional deficits
    surplus_debt_fy["delta_conv_deficits_totsurp_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["delta_conv_deficits_totsurp_fy"][fy[t]] = -thumbs[
            "conv_deficit"
        ][fy[t]]

    # Change in total surplus
    surplus_debt_fy["delta_totsurp_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["delta_totsurp_fy"][fy[t]] = (
            revenues_fy["delta_total_rev_fy"][fy[t]]
            - outlays_fy["delta_tot_outlays_fy"][fy[t]]
            - thumbs["conv_deficit"][fy[t]]
        )

    # Change in primary surplus
    surplus_debt_fy["delta_primsurp_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["delta_primsurp_fy"][fy[t]] = (
            surplus_debt_fy["delta_totsurp_fy"][fy[t]]
            + outlays_fy["delta_int_fy"][fy[t]]
        )

    # Change in ON budget total surplus
    surplus_debt_fy["delta_totsurp_on_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["delta_totsurp_on_fy"][fy[t]] = (
            revenues_fy["delta_total_on_budget_rev_fy"][fy[t]]
            - outlays_fy["delta_tot_outlays_on_fy"][fy[t]]
        )

    # Change in OFF budget total surplus
    surplus_debt_fy["delta_totsurp_off_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["delta_totsurp_off_fy"][fy[t]] = (
            revenues_fy["delta_total_off_budget_rev_fy"][fy[t]]
            - outlays_fy["delta_tot_outlays_off_fy"][fy[t]]
        )

    # Cumulative Surplus
    surplus_debt_fy["cum_surplus"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        surplus_debt_fy["cum_surplus"][fy[t]] = (
            surplus_debt_fy["cum_surplus"][fy[t - 1]]
            + surplus_debt_fy["delta_totsurp_fy"][fy[t]]
        )

    # Levels
    surplus_debt_fy["revenues"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["prim_out"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["net_int"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["outlays"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["prim_surp"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["surp"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["debt"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_revenues"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_prim_out"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_net_int"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_surp"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_debt"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        surplus_debt_fy["revenues"][fy[t]] = (
            base_fy["revenues"][fy[t]] + revenues_fy["delta_total_rev_fy"][fy[t]]
        )
        surplus_debt_fy["prim_out"][fy[t]] = (
            base_fy["prim_out"][fy[t]] + outlays_fy["delta_prim_outlays_fy"][fy[t]]
        )
        surplus_debt_fy["net_int"][fy[t]] = (
            base_fy["net_int"][fy[t]] + outlays_fy["delta_int_fy"][fy[t]]
        )
        surplus_debt_fy["outlays"][fy[t]] = (
            surplus_debt_fy["prim_out"][fy[t]] + surplus_debt_fy["net_int"][fy[t]]
        )
        surplus_debt_fy["prim_surp"][fy[t]] = (
            base_fy["prim_surp"][fy[t]] + surplus_debt_fy["delta_primsurp_fy"][fy[t]]
        )
        surplus_debt_fy["surp"][fy[t]] = (
            base_fy["surp"][fy[t]] + surplus_debt_fy["delta_totsurp_fy"][fy[t]]
        )
        surplus_debt_fy["debt"][fy[t]] = (
            base_fy["debt"][fy[t]] - surplus_debt_fy["cum_surplus"][fy[t]]
        )
        surplus_debt_fy["delta_revenues"][fy[t]] = (
            surplus_debt_fy["revenues"][fy[t]] - base_fy["revenues"][fy[t]]
        )
        surplus_debt_fy["delta_prim_out"][fy[t]] = (
            surplus_debt_fy["prim_out"][fy[t]] - base_fy["prim_out"][fy[t]]
        )
        surplus_debt_fy["delta_net_int"][fy[t]] = (
            surplus_debt_fy["net_int"][fy[t]] - base_fy["net_int"][fy[t]]
        )
        surplus_debt_fy["delta_surp"][fy[t]] = (
            surplus_debt_fy["surp"][fy[t]] - base_fy["surp"][fy[t]]
        )
        surplus_debt_fy["delta_debt"][fy[t]] = (
            surplus_debt_fy["debt"][fy[t]] - base_fy["debt"][fy[t]]
        )

    # Ratios
    surplus_debt_fy["rev_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["prim_out_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["net_int_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["surp_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["prim_surp_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["finaldebtratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["base_rev_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["base_prim_out_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["base_net_int_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["base_surp_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["base_prim_surp_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["basedebtratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_rev_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_out_ratio"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    surplus_debt_fy["delta_prim_out_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["delta_net_int_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["delta_surp_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["delta_prim_surp_ratio"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    surplus_debt_fy["delta_debt_to_gdp"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        surplus_debt_fy["rev_ratio"][fy[t]] = (
            100 * (surplus_debt_fy["revenues"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["prim_out_ratio"][fy[t]] = (
            100 * (surplus_debt_fy["prim_out"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["net_int_ratio"][fy[t]] = (
            100 * (surplus_debt_fy["net_int"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["surp_ratio"][fy[t]] = (
            100 * (surplus_debt_fy["surp"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["prim_surp_ratio"][fy[t]] = (
            100 * (surplus_debt_fy["prim_surp"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["finaldebtratio"][fy[t]] = (
            100 * (surplus_debt_fy["debt"][fy[t]]) / alt_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["base_rev_ratio"][fy[t]] = (
            100 * (base_fy["revenues"][fy[t]]) / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["base_prim_out_ratio"][fy[t]] = (
            100 * (base_fy["prim_out"][fy[t]]) / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["base_net_int_ratio"][fy[t]] = (
            100 * (base_fy["net_int"][fy[t]]) / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["base_surp_ratio"][fy[t]] = (
            100 * (base_fy["surp"][fy[t]]) / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["basedebtratio"][fy[t]] = (
            100 * (base_fy["debt"][fy[t]]) / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["delta_rev_ratio"][fy[t]] = (
            surplus_debt_fy["rev_ratio"][fy[t]]
            - surplus_debt_fy["base_rev_ratio"][fy[t]]
        )
        surplus_debt_fy["delta_out_ratio"][fy[t]] = 100 * (
            surplus_debt_fy["outlays"][fy[t]] / alt_fy["gdp"][fy[t]]
            - base_fy["outlays"][fy[t]] / base_fy["gdp"][fy[t]]
        )
        surplus_debt_fy["delta_prim_out_ratio"][fy[t]] = (
            surplus_debt_fy["prim_out_ratio"][fy[t]]
            - surplus_debt_fy["base_prim_out_ratio"][fy[t]]
        )
        surplus_debt_fy["delta_net_int_ratio"][fy[t]] = (
            surplus_debt_fy["net_int_ratio"][fy[t]]
            - surplus_debt_fy["base_net_int_ratio"][fy[t]]
        )
        surplus_debt_fy["delta_surp_ratio"][fy[t]] = (
            surplus_debt_fy["surp_ratio"][fy[t]]
            - surplus_debt_fy["base_surp_ratio"][fy[t]]
        )
        surplus_debt_fy["delta_prim_surp_ratio"][fy[t]] = (
            surplus_debt_fy["prim_surp_ratio"][fy[t]]
            - base_fy["prim_surp_ratio"][fy[t]]
        )
        surplus_debt_fy["delta_debt_to_gdp"][fy[t]] = (
            surplus_debt_fy["finaldebtratio"][fy[t]]
            - surplus_debt_fy["basedebtratio"][fy[t]]
        )

    dynamic_score_fy = pd.DataFrame(index=fy)

    for t in range(start_index, num_periods):
        year_t = fy[t]

        dynamic_score_fy.loc[year_t, "Revenues"] = surplus_debt_fy["revenues"][year_t]
        dynamic_score_fy.loc[year_t, "Revenues (Baseline)"] = base_fy["revenues"][
            year_t
        ]
        dynamic_score_fy.loc[year_t, "Outlays"] = surplus_debt_fy["outlays"][year_t]
        dynamic_score_fy.loc[year_t, "Outlays (Baseline)"] = base_fy["outlays"][year_t]
        dynamic_score_fy.loc[year_t, "Primary Surplus"] = surplus_debt_fy["prim_surp"][
            year_t
        ]
        dynamic_score_fy.loc[year_t, "Primary Surplus (Baseline)"] = base_fy[
            "prim_surp"
        ][year_t]
        dynamic_score_fy.loc[year_t, "Debt"] = surplus_debt_fy["debt"][year_t]
        dynamic_score_fy.loc[year_t, "Debt (Baseline)"] = base_fy["debt"][year_t]
        dynamic_score_fy.loc[
            year_t, "Debt-to-GDP (percentage points)"
        ] = surplus_debt_fy["finaldebtratio"][year_t]
        dynamic_score_fy.loc[
            year_t, "Debt-to-GDP (Baseline, percentage points)"
        ] = surplus_debt_fy["basedebtratio"][year_t]
        conv_def = thumbs["conv_deficit"][year_t]
        fb_primary_def = -surplus_debt_fy["delta_primsurp_fy"][year_t] - conv_def
        total_primary_def = conv_def + fb_primary_def
        dynamic_score_fy.loc[year_t, "Change in Conv Primary Deficit"] = conv_def
        dynamic_score_fy.loc[year_t, "Change in Conv Debt Service"] = outlays_fy[
            "conv_debtserv"
        ][year_t]
        dynamic_score_fy.loc[year_t, "Change in Conv Total Deficit"] = (
            conv_def + outlays_fy["conv_debtserv"][year_t]
        )
        dynamic_score_fy.loc[year_t, "FB Primary Deficit: Revenues"] = -revenues_fy[
            "delta_total_rev_fy"
        ][year_t]
        dynamic_score_fy.loc[
            year_t, "FB Primary Deficit: Mandatory Spending"
        ] = outlays_fy["delta_total_mandatory_fy"][year_t]
        dynamic_score_fy.loc[
            year_t, "FB Primary Deficit: Discretionary Spending"
        ] = outlays_fy["delta_disc_fy"][year_t]
        dynamic_score_fy.loc[year_t, "FB Total Primary Deficit"] = fb_primary_def
        dynamic_score_fy.loc[year_t, "FB Debt Service"] = outlays_fy["fb_debtserv"][
            year_t
        ]
        dynamic_score_fy.loc[year_t, "FB Interest Rate Effects"] = outlays_fy[
            "delta_tot_rate_effect_fy"
        ][year_t]
        dynamic_score_fy.loc[year_t, "FB Net Interest"] = (
            outlays_fy["fb_debtserv"][year_t]
            + outlays_fy["delta_tot_rate_effect_fy"][year_t]
        )
        dynamic_score_fy.loc[year_t, "FB Total Deficit"] = (
            fb_primary_def
            + outlays_fy["fb_debtserv"][year_t]
            + outlays_fy["delta_tot_rate_effect_fy"][year_t]
        )
        dynamic_score_fy.loc[year_t, "Change in Total Net Interest"] = outlays_fy[
            "delta_int_fy"
        ][year_t]
        dynamic_score_fy.loc[
            year_t, "Change in Total Primary Deficit"
        ] = total_primary_def
        dynamic_score_fy.loc[year_t, "Total Effect on Total Deficit"] = (
            total_primary_def + outlays_fy["delta_int_fy"][year_t]
        )

    return alt_fy, outlays_fy, surplus_debt_fy, dynamic_score_fy


def gen_tables(
    base_fy,
    all_alt_fy,
    fy,
    start_index,
    outlays_fy,
    revenues_fy,
    surplus_debt_fy,
    alt_name,
    file_output_path,
    years,
    dynamic_score_fy,
    n_hist_output,
):

    num_periods = len(fy)
    output_start = start_index - n_hist_output
    table_years = list(fy[output_start:])

    macro_vars_labels = [
        "Real Gross Domestic Product",
        "Civilian Unemployment Rate: 16 yr +",
        "CPI-U: All Items",
        "ECI: Wages & Salaries: Pvt Industry Workers",
        "Federal Funds Rate",
        "3-Month Treasury Bills",
        "10-Year Treasury Notes",
    ]

    macro_vars = ["qgdp", "ruc", "cpiu", "lswp", "rmff", "r3mo", "r10yr"]

    sum_vars_labels = [
        "Nominal GDP (FY)",
        "Nominal GDP (FY) (Baseline)",
        "Real Gross Domestic Product",
        "Real Gross Domestic Product (Baseline)",
        "Civilian Unemployment Rate: 16 yr +",
        "Civilian Unemployment Rate: 16 yr + (Baseline)",
        "CPI-U: All Items",
        "CPI-U: All Items (Baseline)",
        "ECI: Wages & Salaries: Pvt Industry Workers",
        "ECI: Wages & Salaries: Pvt Industry Workers (Baseline)",
        "Federal Funds Rate",
        "Federal Funds Rate (Baseline)",
        "3-Month Treasury Bills",
        "3-Month Treasury Bills (Baseline)",
        "10-Year Treasury Notes",
        "10-Year Treasury Notes (Baseline)",
    ]

    sum_vars = [
        "gdp",
        "gdp",
        "qgdp",
        "qgdp",
        "ruc",
        "ruc",
        "cpiu",
        "cpiu",
        "lswp",
        "lswp",
        "rmff",
        "rmff",
        "r3mo",
        "r3mo",
        "r10yr",
        "r10yr",
    ]

    # Overwrite the exceptions that should be using percentage point differences, instead of percentage differences
    macro_pp_diff_names = [
        "ruc",
        "rmff",
        "r3mo",
        "r10yr",
    ]

    macro_pp_diff_labels = [
        "Civilian Unemployment Rate: 16 yr +",
        "Federal Funds Rate",
        "3-Month Treasury Bills",
        "10-Year Treasury Notes",
    ]

    num_agg_overwrite = len(macro_pp_diff_names)
    num_macro = len(macro_vars)

    # Generate deltas in macro variables of interest
    del_macro_fy = {}
    del_macro_fy[alt_name] = {}
    for j in range(0, num_macro):
        del_macro_fy[alt_name][macro_vars_labels[j]] = {}
        for t in range(start_index, num_periods):

            if base_fy[macro_vars[j]][fy[t]] == 0:
                del_macro_fy[alt_name][macro_vars_labels[j]][fy[t]] = "NaN"
            else:
                del_macro_fy[alt_name][macro_vars_labels[j]][fy[t]] = (
                    all_alt_fy[alt_name][macro_vars[j]][fy[t]]
                    / base_fy[macro_vars[j]][fy[t]]
                    - 1
                ) * 100
    # Overwrite the variables that need to be in p.p. differences
    for k in range(0, num_agg_overwrite):
        for t in range(start_index, num_periods):
            del_macro_fy[alt_name][macro_pp_diff_labels[k]][fy[t]] = (
                all_alt_fy[alt_name][macro_pp_diff_names[k]][fy[t]]
                - base_fy[macro_pp_diff_names[k]][fy[t]]
            )

    # Generate the tables in dataframes with labels
    sum_table = {}
    sum_table[alt_name] = {}

    for j in range(0, len(sum_vars_labels)):
        sum_table[alt_name][sum_vars_labels[j]] = {}
    for t in range(start_index, num_periods):
        sum_table[alt_name][sum_vars_labels[0]][fy[t]] = all_alt_fy[alt_name][
            sum_vars[0]
        ][fy[t]]
        sum_table[alt_name][sum_vars_labels[1]][fy[t]] = base_fy[sum_vars[1]][fy[t]]
        sum_table[alt_name][sum_vars_labels[2]][fy[t]] = all_alt_fy[alt_name]["qgdp"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[3]][fy[t]] = base_fy["qgdp"][fy[t]]
        sum_table[alt_name][sum_vars_labels[4]][fy[t]] = all_alt_fy[alt_name]["ruc"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[5]][fy[t]] = base_fy["ruc"][fy[t]]
        sum_table[alt_name][sum_vars_labels[6]][fy[t]] = all_alt_fy[alt_name]["cpiu"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[7]][fy[t]] = base_fy["cpiu"][fy[t]]
        sum_table[alt_name][sum_vars_labels[8]][fy[t]] = all_alt_fy[alt_name]["lswp"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[9]][fy[t]] = base_fy["lswp"][fy[t]]
        sum_table[alt_name][sum_vars_labels[10]][fy[t]] = all_alt_fy[alt_name]["rmff"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[11]][fy[t]] = base_fy["rmff"][fy[t]]
        sum_table[alt_name][sum_vars_labels[12]][fy[t]] = all_alt_fy[alt_name]["r3mo"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[13]][fy[t]] = base_fy["r3mo"][fy[t]]
        sum_table[alt_name][sum_vars_labels[14]][fy[t]] = all_alt_fy[alt_name]["r10yr"][
            fy[t]
        ]
        sum_table[alt_name][sum_vars_labels[15]][fy[t]] = base_fy["r10yr"][fy[t]]

    # Fill history directly from baseline levels
    for t in range(output_start, start_index):
        year_t = fy[t]
        sum_table[alt_name][sum_vars_labels[0]][year_t] = base_fy["gdp"][year_t]
        sum_table[alt_name][sum_vars_labels[1]][year_t] = base_fy["gdp"][year_t]
        sum_table[alt_name][sum_vars_labels[2]][year_t] = base_fy["qgdp"][year_t]
        sum_table[alt_name][sum_vars_labels[3]][year_t] = base_fy["qgdp"][year_t]
        sum_table[alt_name][sum_vars_labels[4]][year_t] = base_fy["ruc"][year_t]
        sum_table[alt_name][sum_vars_labels[5]][year_t] = base_fy["ruc"][year_t]
        sum_table[alt_name][sum_vars_labels[6]][year_t] = base_fy["cpiu"][year_t]
        sum_table[alt_name][sum_vars_labels[7]][year_t] = base_fy["cpiu"][year_t]
        sum_table[alt_name][sum_vars_labels[8]][year_t] = base_fy["lswp"][year_t]
        sum_table[alt_name][sum_vars_labels[9]][year_t] = base_fy["lswp"][year_t]
        sum_table[alt_name][sum_vars_labels[10]][year_t] = base_fy["rmff"][year_t]
        sum_table[alt_name][sum_vars_labels[11]][year_t] = base_fy["rmff"][year_t]
        sum_table[alt_name][sum_vars_labels[12]][year_t] = base_fy["r3mo"][year_t]
        sum_table[alt_name][sum_vars_labels[13]][year_t] = base_fy["r3mo"][year_t]
        sum_table[alt_name][sum_vars_labels[14]][year_t] = base_fy["r10yr"][year_t]
        sum_table[alt_name][sum_vars_labels[15]][year_t] = base_fy["r10yr"][year_t]

        dynamic_score_fy[alt_name].loc[year_t, "Revenues"] = base_fy["revenues"][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Revenues (Baseline)"] = base_fy[
            "revenues"
        ][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Outlays"] = base_fy["outlays"][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Outlays (Baseline)"] = base_fy[
            "outlays"
        ][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Primary Surplus"] = base_fy[
            "prim_surp"
        ][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Primary Surplus (Baseline)"] = base_fy[
            "prim_surp"
        ][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Debt"] = base_fy["debt"][year_t]
        dynamic_score_fy[alt_name].loc[year_t, "Debt (Baseline)"] = base_fy["debt"][
            year_t
        ]
        dynamic_score_fy[alt_name].loc[year_t, "Debt-to-GDP (percentage points)"] = (
            100 * base_fy["debt"][year_t] / base_fy["gdp"][year_t]
        )
        dynamic_score_fy[alt_name].loc[
            year_t, "Debt-to-GDP (Baseline, percentage points)"
        ] = (100 * base_fy["debt"][year_t] / base_fy["gdp"][year_t])

    # Generate two tables- one for economic effects and one for budgetary effects
    file_name = alt_name.replace("_alternative_economics", "")

    dyn_df = dynamic_score_fy[alt_name].reindex(fy[output_start:num_periods])
    dyn_df.index = [str(dt.year) for dt in dyn_df.index]
    dyn_df_trans = dyn_df.T

    sum_data = pd.DataFrame(sum_table[alt_name], index=table_years)
    sum_data.index = [
        str(dt.year) if hasattr(dt, "year") else str(dt) for dt in sum_data.index
    ]
    sum_data_trans = sum_data.T
    dyn_df_trans.index.name = "billions"

    # Save output as CSVs
    dyn_df_trans.to_csv(
        file_output_path / f"{file_name}_budgetary_effects.csv", float_format="%.2f"
    )
    sum_data_trans.to_csv(
        file_output_path / f"{file_name}_economic_effects.csv", float_format="%.2f"
    )
