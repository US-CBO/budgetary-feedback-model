# Purpose: This code computes the effects on net interest costs
import numpy as np
import pandas as pd
import warnings

warnings.simplefilter(action="ignore", category=pd.errors.PerformanceWarning)


def net_int_func(
    thumbs,
    base_cy,
    base_fy,
    alt_cy,
    alt_fy,
    cy,
    fy,
    start_index,
    outlays_fy,
    revenues_fy,
    toggle_net_int_opt,
):

    num_periods = len(fy)
    rel_cy = pd.DataFrame([], index=cy)

    # ===========================================================================
    #                    Net Interest Costs - Rate Effects
    # ===========================================================================
    if toggle_net_int_opt == 0:
        # Changes in 7-year delta equivalent of shifting the effective rate.
        rel_cy["delta_7_year"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
        for t in range(0, num_periods):
            rel_cy["delta_7_year"][cy[t]] = (
                alt_cy["r7yr"][cy[t]] - base_cy["r7yr"][cy[t]]
            )

        # Total Rate Effect Excluding Indexed Securities
        outlays_fy["rateefctmerged"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
        count = 1
        for i in range(start_index, num_periods):
            thumbname = "RATE" + str(count)
            for t in range(start_index, num_periods):
                outlays_fy["rateefctmerged"][fy[t]] = (
                    outlays_fy["rateefctmerged"][fy[t]]
                    + thumbs[thumbname][fy[t]] * rel_cy["delta_7_year"][cy[i]]
                )
            count = count + 1

        # Change in inflation
        rel_cy["delta_inflation"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
        for t in range(1, num_periods):
            rel_cy["delta_inflation"][cy[t]] = 100 * (
                (alt_cy["cpiu"][cy[t]] / alt_cy["cpiu"][cy[t - 1]] - 1)
                - (base_cy["cpiu"][cy[t]] / base_cy["cpiu"][cy[t - 1]] - 1)
            )

        # Effect of higher inflation on indexed securities
        outlays_fy["delta_index_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
        count = 1
        for i in range(start_index, num_periods):
            thumbname = "INFL" + str(count)
            for t in range(start_index, num_periods):
                outlays_fy["delta_index_fy"][fy[t]] = (
                    outlays_fy["delta_index_fy"][fy[t]]
                    + thumbs[thumbname][fy[t]] * rel_cy["delta_inflation"][cy[i]]
                )
            count = count + 1

    elif toggle_net_int_opt == 1:
        outlays_fy["rateefctmerged"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
        outlays_fy["delta_index_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)

    # ===========================================================================
    #              Net Interest Costs: Debt Service (always computed)
    # ===========================================================================
    # Note: rateefctmerged captures the impact of interest rate changes on outlays
    #       associated with EXISTING debt. debtserv captures the impact of new debt
    #       on interest payment outlays. delta_index_fy captures the outlays
    #       associated with indexed securities.
    # ===========================================================================
    # Change in budget surplus EXCLUDING interest rate effects (FY,Bil.$)
    outlays_fy["delta_surp_excl_int_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_surp_excl_int_fy"][fy[t]] = (
            revenues_fy["delta_total_rev_fy"][fy[t]]
            - outlays_fy["delta_prim_outlays_fy"][fy[t]]
            - thumbs["conv_deficit"][fy[t]]
        )

    # Change in primary surplus, adjusted to include interest rate effects (FY,Bil.$)
    outlays_fy["delta_prim_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_prim_fy"][fy[t]] = (
            outlays_fy["delta_surp_excl_int_fy"][fy[t]]
            - outlays_fy["rateefctmerged"][fy[t]]
            - outlays_fy["delta_index_fy"][fy[t]]
        )

    # Decomposition of debt service (only computed when rate effect is on)
    # Always initialize so downstream code in Results_BFM can reference them.
    outlays_fy["conv_debtserv"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    outlays_fy["fb_debtserv"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    if toggle_net_int_opt == 0:
        count = 1
        for t in range(start_index, num_periods):
            thumbname = "DEBT" + str(count)
            for j in range(start_index, num_periods):
                outlays_fy["conv_debtserv"][fy[j]] += (
                    thumbs[thumbname][fy[j]]
                    * thumbs["conv_deficit"][fy[t]]
                    * (alt_fy["r3yr"][fy[t]] / base_fy["r3yr"][fy[t]])
                )
                fb_def = (
                    -outlays_fy["delta_prim_fy"][fy[t]] - thumbs["conv_deficit"][fy[t]]
                )
                outlays_fy["fb_debtserv"][fy[j]] += (
                    thumbs[thumbname][fy[j]]
                    * fb_def
                    * (alt_fy["r3yr"][fy[t]] / base_fy["r3yr"][fy[t]])
                )
            count += 1

    # Change in outlays resulting from a primary deficit shock (FY,Bil.$)
    # Note: The negative sign ensures that increases in surplus decreases the debtserv.
    outlays_fy["debtserv"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    count = 1
    for t in range(start_index, num_periods):
        thumbname = "DEBT" + str(count)
        for j in range(start_index, num_periods):
            outlays_fy["debtserv"][fy[j]] = outlays_fy["debtserv"][fy[j]] + thumbs[
                thumbname
            ][fy[j]] * (-outlays_fy["delta_prim_fy"][fy[t]]) * (
                alt_fy["r3yr"][fy[t]] / base_fy["r3yr"][fy[t]]
            )
        count = count + 1

    # Total change in interest payment outlays excluding debt service (FY,Bil.$)
    outlays_fy["delta_tot_rate_effect_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_tot_rate_effect_fy"][fy[t]] = (
            outlays_fy["rateefctmerged"][fy[t]] + outlays_fy["delta_index_fy"][fy[t]]
        )

    # Total change in interest payment outlays (FY,Bil.$)
    outlays_fy["delta_int_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_int_fy"][fy[t]] = (
            outlays_fy["rateefctmerged"][fy[t]]
            + outlays_fy["debtserv"][fy[t]]
            + outlays_fy["delta_index_fy"][fy[t]]
        )

    return outlays_fy, alt_fy


# ===========================================================================
#                                    END
# ===========================================================================
