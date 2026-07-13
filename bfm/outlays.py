# Purpose: This code computes the effects on primary outlays
import numpy as np
import pandas as pd


def outlays_func(
    thumbs, base_cy, base_fy, alt_cy, alt_fy, cy, fy, start_index, toggle_disc_on
):

    num_periods = len(fy)
    rel_cy = pd.DataFrame([], index=cy)
    rel_fy = pd.DataFrame([], index=fy)
    outlays_cy = pd.DataFrame([], index=cy)
    outlays_fy = pd.DataFrame([], index=fy)

    # ===========================================================================
    #                            MANDATORY SPENDING
    # ===========================================================================
    # The following eight outlay categories fall under the federal government’s mandatory spending:
    # 	    (1) social security’s old-age, survivors, and disability insurance
    # 	    (2) other indexed entitlement programs
    # 	    (3) Medicare
    # 	    (4) Medicaid
    #    	(5) unemployment insurance
    #    	(6) supplemental nutrition assistance program (SNAP)
    #    	(7) tax credits (earned income tax credit (EITC), child tax credit (CTC), American opportunity tax credit (AOC)
    #    	(8) child nutrition program.
    # ===========================================================================

    # ===========================================================================
    #                     MANDATORY SPENDING: Social Security
    # ===========================================================================
    # Social Security outlays respond to two forces:
    #   (1) COLA adjustments -- driven by changes in consumer prices (CPI-W)
    #   (2) Benefit levels   -- driven by changes in wages (ECI: Private wages)
    #
    # CPI-W is measured in Q3 (July-September) of the prior calendar year,
    # consistent with SSA's annual Cost-of-Living Adjustment (COLA) methodology.
    # ===========================================================================
    # Price index levels (CPI-W, Q3) used for COLA calculations
    base_cy["cpiw_nsa_q3_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    alt_cy["cpiw_nsa_q3_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        base_cy["cpiw_nsa_q3_indx"][cy[t]] = (
            base_cy["cpiw_nsa_q3_indx"][cy[t - 1]]
            * base_cy["cpiw_nsa_q3"][cy[t]]
            / base_cy["cpiw_nsa_q3"][cy[t - 1]]
        )
        alt_cy["cpiw_nsa_q3_indx"][cy[t]] = (
            alt_cy["cpiw_nsa_q3_indx"][cy[t - 1]]
            * alt_cy["cpiw_nsa_q3"][cy[t]]
            / alt_cy["cpiw_nsa_q3"][cy[t - 1]]
        )

    # Prices and wages relative to baseline levels
    rel_cy["cpiw_q3_rel"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    rel_cy["cpiw_rel"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    rel_cy["lswp_rel"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(0, num_periods):
        rel_cy["cpiw_q3_rel"][cy[t]] = (
            alt_cy["cpiw_nsa_q3_indx"][cy[t]] / base_cy["cpiw_nsa_q3_indx"][cy[t]]
        )
        rel_cy["cpiw_rel"][cy[t]] = alt_cy["cpiw"][cy[t]] / base_cy["cpiw"][cy[t]]
        rel_cy["lswp_rel"][cy[t]] = alt_cy["lswp"][cy[t]] / base_cy["lswp"][cy[t]]

    # Change in Social Security outlays (bil.$) from a change in inflation (COLA)
    outlays_fy["delta_ss_cola_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_ss_cola_fy"][fy[t]] = thumbs["SS1COLA"][fy[t]] * (
            rel_cy["cpiw_rel"][cy[t - 1]] - 1
        )

    # Change in Social Security outlays (bil.$) from a change in wages
    outlays_fy["delta_ss_wages_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_ss_wages_fy"][fy[t]] = thumbs["SS1WAGES"][fy[t]] * (
            rel_cy["lswp_rel"][cy[t - 2]] - 1
        )

    # Total change in Social Security outlays (bil.$)
    outlays_fy["delta_total_ss_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_total_ss_fy"][fy[t]] = (
            outlays_fy["delta_ss_cola_fy"][fy[t]]
            + outlays_fy["delta_ss_wages_fy"][fy[t]]
        )

    # ===========================================================================
    #                MANDATORY SPENDING: Other Indexed Entitlements
    # ===========================================================================
    # Indexed entitlements (e.g., SSI, veterans' compensation) are adjusted
    # annually using CPI-W measured in Q3 of the prior calendar year.
    # ===========================================================================
    # Change in other indexed entitlement program outlays (bil.$) from a change in inflation  (COLA)
    outlays_fy["delta_other_cola_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_other_cola_fy"][fy[t]] = thumbs["ENTITLE1NEW"][fy[t]] * (
            rel_cy["cpiw_q3_rel"][cy[t - 1]] - 1
        )

    # Change in indexed entitlement program outlays (bil.$) from a change in inflation and wages
    outlays_fy["delta_cola_wages_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_cola_wages_fy"][fy[t]] = (
            outlays_fy["delta_other_cola_fy"][fy[t]]
            + outlays_fy["delta_ss_cola_fy"][fy[t]]
            + outlays_fy["delta_ss_wages_fy"][fy[t]]
        )

    # ===========================================================================
    #                     MANDATORY SPENDING: Medicare
    # ===========================================================================
    # Weighted inflation measure for Medicare outlays (proxy for the Medicare market basket)
    # using CPI-U and ECI: Wages and Salaries. Following the Medicare reimbursement rule,
    # we adjust for Medicare productivity growth, using a 10-year geometric average to smooth fluctuations.
    # ===========================================================================
    # Medicare market basket index (baseline and alternative)
    base_fy["medicare_basket"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    alt_fy["medicare_basket"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["medicare_basket"][fy[t]] = base_fy["medicare_basket"][fy[t - 1]] * (
            1
            + thumbs["medicare_inf_lswp_wt"][fy[t]] * base_fy["lswp_pcy"][fy[t]]
            + thumbs["medicare_inf_cpiu_wt"][fy[t]] * base_fy["cpiu_pcy"][fy[t]]
            - (
                (base_fy["mfpnfp"][fy[t]] / base_fy["mfpnfp"][fy[t - 10]]) ** (1 / 10)
                - 1
            )
        )
        alt_fy["medicare_basket"][fy[t]] = alt_fy["medicare_basket"][fy[t - 1]] * (
            1
            + thumbs["medicare_inf_lswp_wt"][fy[t]] * alt_fy["lswp_pcy"][fy[t]]
            + thumbs["medicare_inf_cpiu_wt"][fy[t]] * alt_fy["cpiu_pcy"][fy[t]]
            - ((alt_fy["mfpnfp"][fy[t]] / alt_fy["mfpnfp"][fy[t - 10]]) ** (1 / 10) - 1)
        )

    # Change in Medicare outlays (bil.$)
    outlays_fy["delta_medicare_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicare_fy"][fy[t]] = thumbs["CARE1PI"][fy[t]] * (
            alt_fy["medicare_basket"][fy[t]] / base_fy["medicare_basket"][fy[t]] - 1
        )

    # ===========================================================================
    #                     MANDATORY SPENDING: Medicaid
    # ===========================================================================
    # Medicaid outlays respond to four types of changes:
    #   (1) Employment to population ratio
    #   (2) Hospital/medical market basket prices (based on Medicare market basket)
    #   (3) Wages & salaries (ECI), general prices (CPI-U), and medical prices (PCE medical)
    # ===========================================================================
    # Effect of the given percentage change in the employment to population ratio (16-64) on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_epop"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_epop"][fy[t]] = thumbs["CAID1EPOP"][fy[t]] * (
            alt_fy["epop1664"][fy[t]] - base_fy["epop1664"][fy[t]]
        )

    # Effect of the given percentage change in the Medicare market basket on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_basket_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_basket_fy"][fy[t]] = thumbs["CAIDBASKET"][fy[t]] * (
            alt_fy["medicare_basket"][fy[t]] / base_fy["medicare_basket"][fy[t]] - 1
        )

    # Effect of the given percentage change in ECI on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_lswp_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_lswp_fy"][fy[t]] = thumbs["CAIDECI"][fy[t]] * (
            alt_fy["lswp"][fy[t]] / base_fy["lswp"][fy[t]] - 1
        )

    # Effect of the given percentage change in CPI-U on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_cpiu_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_cpiu_fy"][fy[t]] = thumbs["CAIDCPIU"][fy[t]] * (
            alt_fy["cpiu"][fy[t]] / base_fy["cpiu"][fy[t]] - 1
        )

    # Effect of the given percentage change in CPIU-Med on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_cpiumed_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_cpiumed_fy"][fy[t]] = thumbs["CAIDCPIUMED"][
            fy[t]
        ] * (alt_fy["pcmed"][fy[t]] / base_fy["pcmed"][fy[t]] - 1)

    # Effect of the given percentage change in prices (ECI, CPI-U, PCMED, and Medicare Market Basket) on Medicaid outlays (bil.$)
    outlays_fy["delta_medicaid_price_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_medicaid_price_fy"][fy[t]] = (
            outlays_fy["delta_medicaid_lswp_fy"][fy[t]]
            + outlays_fy["delta_medicaid_cpiu_fy"][fy[t]]
            + outlays_fy["delta_medicaid_cpiumed_fy"][fy[t]]
            + outlays_fy["delta_medicaid_basket_fy"][fy[t]]
        )

    # Total change in Medicaid outlays  that arises from changes in the population, prices, and labor costs (bil.$)
    outlays_fy["delta_total_medicaid_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_total_medicaid_fy"][fy[t]] = (
            outlays_fy["delta_medicaid_epop"][fy[t]]
            + outlays_fy["delta_medicaid_price_fy"][fy[t]]
        )

    # ===========================================================================
    #              MANDATORY SPENDING: Unemployment Insurance
    # ===========================================================================
    # Total unemployed persons (totunemp): Civilian Unemployment Rate (in % pts, thus *0.01) x Civilian Labor Force (millions)
    base_fy["totunemp"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    alt_fy["totunemp"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["totunemp"][fy[t]] = 0.01 * base_fy["ruc"][fy[t]] * base_fy["lc"][fy[t]]
        alt_fy["totunemp"][fy[t]] = 0.01 * alt_fy["ruc"][fy[t]] * alt_fy["lc"][fy[t]]

    # Total spells of unemployment in the population in a year (totspells): the number of unemployment spells per unemployeed person x the number of unemployed
    base_fy["totspells"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    alt_fy["totspells"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["totspells"][fy[t]] = (
            thumbs["TOTSPELLS_SCALAR"][fy[t]] * base_fy["totunemp"][fy[t]]
        )
        alt_fy["totspells"][fy[t]] = (
            thumbs["TOTSPELLS_SCALAR"][fy[t]] * alt_fy["totunemp"][fy[t]]
        )

    # Total amount of unemployment benefits paid out in a year (benefi): the share of insured unemployment x total spells of unemployment in the population in a year
    base_fy["benefi"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    alt_fy["benefi"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["benefi"][fy[t]] = thumbs["IURTUR"][fy[t]] * base_fy["totspells"][fy[t]]
        alt_fy["benefi"][fy[t]] = thumbs["IURTUR"][fy[t]] * alt_fy["totspells"][fy[t]]

    # Change in wages/salaries of private industry workers (awbafact) grows with lswp
    base_fy["awbafact"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    alt_fy["awbafact"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["awbafact"][fy[t]] = base_fy["lswp"][fy[t]] / base_fy["lswp"][fy[t - 1]]
        alt_fy["awbafact"][fy[t]] = alt_fy["lswp"][fy[t]] / alt_fy["lswp"][fy[t - 1]]

    # Average weekly unemployment benefit amount (cboawba) grows with lswp
    base_fy["cboawba"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    alt_fy["cboawba"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    base_fy["cboawba"][fy[start_index]] = thumbs["cboawba"][fy[start_index]]
    alt_fy["cboawba"][fy[start_index]] = thumbs["cboawba"][fy[start_index]]
    for t in range(start_index + 1, num_periods):
        base_fy["cboawba"][fy[t]] = (
            base_fy["cboawba"][fy[t - 1]] * base_fy["awbafact"][fy[t]]
        )
        alt_fy["cboawba"][fy[t]] = (
            alt_fy["cboawba"][fy[t - 1]] * alt_fy["awbafact"][fy[t]]
        )

    # Total unemployment benefit outlays, in millions (scenaben): average duration of unemployment (in weeks) x total number of insured unemployment spells x average weekly benefit amount
    base_fy["scenaben"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    alt_fy["scenaben"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["scenaben"][fy[t]] = (
            thumbs["AVDUR"][fy[t]]
            * base_fy["benefi"][fy[t]]
            * base_fy["cboawba"][fy[t]]
        )
        alt_fy["scenaben"][fy[t]] = (
            thumbs["AVDUR"][fy[t]] * alt_fy["benefi"][fy[t]] * alt_fy["cboawba"][fy[t]]
        )

    # Change in total unemployment benefit outlays (in billions of dollars)
    outlays_fy["delta_ui_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_ui_fy"][fy[t]] = 0.001 * (
            alt_fy["scenaben"][fy[t]] - base_fy["scenaben"][fy[t]]
        )

    # ===========================================================================
    #      MANDATORY SPENDING: Supplemental Nutrition Assistance Program
    # ===========================================================================
    # CPIU Food At Home (Q2-Q2)
    base_cy["cpiunfood_q2_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    alt_cy["cpiunfood_q2_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        base_cy["cpiunfood_q2_indx"][cy[t]] = (
            base_cy["cpiunfood_q2_indx"][cy[t - 1]]
            * base_cy["cpiunfood_q2"][cy[t]]
            / base_cy["cpiunfood_q2"][cy[t - 1]]
        )
        alt_cy["cpiunfood_q2_indx"][cy[t]] = (
            alt_cy["cpiunfood_q2_indx"][cy[t - 1]]
            * alt_cy["cpiunfood_q2"][cy[t]]
            / alt_cy["cpiunfood_q2"][cy[t - 1]]
        )

    # Price relative to baseline for cpiunfood (Q2-Q2)
    rel_cy["cpiunfood_q2_rel"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(0, num_periods):
        rel_cy["cpiunfood_q2_rel"][cy[t]] = (
            alt_cy["cpiunfood_q2_indx"][cy[t]] / base_cy["cpiunfood_q2_indx"][cy[t]]
        )

    # Effect of the given percentage increase in inflation on SNAP outlays (bil. $)
    outlays_fy["delta_snap_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index + 1, num_periods):
        outlays_fy["delta_snap_fy"][fy[t]] = thumbs["SNAP1PI"][fy[t]] * (
            rel_cy["cpiunfood_q2_rel"][cy[t - 1]] - 1
        )

    # ==========================================================================
    #                    MANDATORY SPENDING: Tax Credits
    # ==========================================================================
    # Chain-Weighted CPI (FY) index relative to the baseline
    rel_fy["cpiuch_fy_rel"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    for t in range(0, num_periods):
        rel_fy["cpiuch_fy_rel"][fy[t]] = (
            alt_fy["cpiuch"][fy[t]] / base_fy["cpiuch"][fy[t]]
        )

    # --------------------------------------------------------------------------
    #                       Earned Income Tax Credit (EITC)
    # --------------------------------------------------------------------------
    # Effect of 1% Higher Wages on EITC (CY)
    outlays_cy["eitc_wage_effect"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["eitc_wage_effect"][cy[t]] = (
            thumbs["EITCW"][fy[t]]
            * (alt_cy["wsd"][cy[t]] / base_cy["wsd"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Employment on EITC (CY)
    outlays_cy["eitc_employment_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["eitc_employment_effect"][cy[t]] = (
            thumbs["EITCE"][fy[t]]
            * (alt_cy["ehhc"][cy[t]] / base_cy["ehhc"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Inflation on EITC (CY)
    outlays_cy["eitc_inflation_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["eitc_inflation_effect"][cy[t]] = (
            thumbs["EITCI"][fy[t]] * (rel_fy["cpiuch_fy_rel"][fy[t - 1]] - 1) * 100
        )

    # Total change in EITC outlays (CY, bil. $)
    outlays_cy["delta_eitc"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["delta_eitc"][cy[t]] = (
            outlays_cy["eitc_wage_effect"][cy[t]]
            + outlays_cy["eitc_employment_effect"][cy[t]]
            + outlays_cy["eitc_inflation_effect"][cy[t]]
        )

    # Total change in EITC outlays (FY, bil. $)
    outlays_fy["delta_eitc_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_eitc_fy"][fy[t]] = (
            1 - thumbs["delta_eitc_fy_wt"][fy[t]]
        ) * outlays_cy["delta_eitc"][cy[t - 1]] + thumbs["delta_eitc_fy_wt"][
            fy[t]
        ] * outlays_cy[
            "delta_eitc"
        ][
            cy[t]
        ]

    # --------------------------------------------------------------------------
    #                            Child Tax Credit
    # --------------------------------------------------------------------------
    # Effect of 1% Higher Wages on Child Tax Credit (CY)
    outlays_cy["childtc_wage_effect"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["childtc_wage_effect"][cy[t]] = (
            thumbs["CHILDW"][fy[t]]
            * (alt_cy["wsd"][cy[t]] / base_cy["wsd"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Employment on Child Tax Credit (CY)
    outlays_cy["childtc_employment_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["childtc_employment_effect"][cy[t]] = (
            thumbs["CHILDE"][fy[t]]
            * (alt_cy["ehhc"][cy[t]] / base_cy["ehhc"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Inflation  on Child Tax Credit (CY)
    outlays_cy["childtc_inflation_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["childtc_inflation_effect"][cy[t]] = (
            thumbs["CHILDI"][fy[t]] * (rel_fy["cpiuch_fy_rel"][fy[t - 1]] - 1) * 100
        )

    # Total change in Child Tax Credit outlays (CY, bil. $)
    outlays_cy["delta_childtc"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["delta_childtc"][cy[t]] = (
            outlays_cy["childtc_wage_effect"][cy[t]]
            + outlays_cy["childtc_employment_effect"][cy[t]]
            + outlays_cy["childtc_inflation_effect"][cy[t]]
        )

    # Total change in Child Tax Credit outlays (FY, bil. $)
    outlays_fy["delta_childtc_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_childtc_fy"][fy[t]] = (
            1 - thumbs["delta_childtc_fy_wt"][fy[t]]
        ) * outlays_cy["delta_childtc"][cy[t - 1]] + thumbs["delta_childtc_fy_wt"][
            fy[t]
        ] * outlays_cy[
            "delta_childtc"
        ][
            cy[t]
        ]

    # --------------------------------------------------------------------------
    #                      American Opportunity Tax Credit
    # --------------------------------------------------------------------------
    # Effect of 1% Higher Wages on American Opportunity Tax Credit (CY)
    outlays_cy["aotc_wage_effect"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["aotc_wage_effect"][cy[t]] = (
            thumbs["AOCW"][fy[t]]
            * (alt_cy["wsd"][cy[t]] / base_cy["wsd"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Employment on American Opportunity Tax Credit (CY)
    outlays_cy["aotc_employment_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["aotc_employment_effect"][cy[t]] = (
            thumbs["AOCE"][fy[t]]
            * (alt_cy["ehhc"][cy[t]] / base_cy["ehhc"][cy[t]] - 1)
            * 100
        )

    # Effect of 1% Higher Inflation  on American Opportunity Tax Credit (CY)
    outlays_cy["aotc_inflation_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        outlays_cy["aotc_inflation_effect"][cy[t]] = (
            thumbs["AOCI"][fy[t]] * (rel_fy["cpiuch_fy_rel"][fy[t - 1]] - 1) * 100
        )

    # Total change in American Opportunity Tax Credit outlays (CY, bil. $)
    outlays_cy["delta_aotc"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        outlays_cy["delta_aotc"][cy[t]] = (
            outlays_cy["aotc_wage_effect"][cy[t]]
            + outlays_cy["aotc_employment_effect"][cy[t]]
            + outlays_cy["aotc_inflation_effect"][cy[t]]
        )

    # Total change in American Opportunity Tax Credit outlays (FY, bil. $)
    outlays_fy["delta_aotc_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["delta_aotc_fy"][fy[t]] = (
            1 - thumbs["delta_aotc_fy_wt"][fy[t]]
        ) * outlays_cy["delta_aotc"][cy[t - 1]] + thumbs["delta_aotc_fy_wt"][
            fy[t]
        ] * outlays_cy[
            "delta_aotc"
        ][
            cy[t]
        ]

    # --------------------------------------------------------------------------
    #                            Total Tax Credits
    # --------------------------------------------------------------------------
    # Total change in tax credits (bil. $)
    outlays_fy["delta_total_taxcred_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_total_taxcred_fy"][fy[t]] = (
            outlays_fy["delta_eitc_fy"][fy[t]]
            + outlays_fy["delta_childtc_fy"][fy[t]]
            + outlays_fy["delta_aotc_fy"][fy[t]]
        )

    # ===========================================================================
    #               MANDATORY SPENDING: Child Nutrition Programs
    # ===========================================================================
    # CPIU Food Away From Home (Q2-Q2)
    base_cy["cpiusfood_q2_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    alt_cy["cpiusfood_q2_indx"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        base_cy["cpiusfood_q2_indx"][cy[t]] = (
            base_cy["cpiusfood_q2_indx"][cy[t - 1]]
            * base_cy["cpiusfood_q2"][cy[t]]
            / base_cy["cpiusfood_q2"][cy[t - 1]]
        )
        alt_cy["cpiusfood_q2_indx"][cy[t]] = (
            alt_cy["cpiusfood_q2_indx"][cy[t - 1]]
            * alt_cy["cpiusfood_q2"][cy[t]]
            / alt_cy["cpiusfood_q2"][cy[t - 1]]
        )

    # Price relative to baseline for CPIU Food away Home (Q2-Q2)
    rel_cy["cpiusfood_q2_rel"] = pd.DataFrame(np.ones((num_periods)), index=cy)
    for t in range(0, num_periods):
        rel_cy["cpiusfood_q2_rel"][cy[t]] = (
            alt_cy["cpiusfood_q2_indx"][cy[t]] / base_cy["cpiusfood_q2_indx"][cy[t]]
        )

    # Change in child nutrition outlays (indexed entitlements).
    outlays_fy["delta_nutrition_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index + 1, num_periods):
        outlays_fy["delta_nutrition_fy"][fy[t]] = thumbs["NUTRITION1PI"][fy[t]] * (
            rel_cy["cpiusfood_q2_rel"][cy[t - 1]] - 1
        )

    # ===========================================================================
    #                MANDATORY SPENDING: Total Mandatory Spending
    # ===========================================================================
    # Total change in mandatory spending (bil. $)
    outlays_fy["delta_total_mandatory_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_total_mandatory_fy"][fy[t]] = (
            outlays_fy["delta_cola_wages_fy"][fy[t]]
            + outlays_fy["delta_nutrition_fy"][fy[t]]
            + outlays_fy["delta_eitc_fy"][fy[t]]
            + outlays_fy["delta_childtc_fy"][fy[t]]
            + outlays_fy["delta_aotc_fy"][fy[t]]
            + outlays_fy["delta_total_medicaid_fy"][fy[t]]
            + outlays_fy["delta_medicare_fy"][fy[t]]
            + outlays_fy["delta_ui_fy"][fy[t]]
            + outlays_fy["delta_snap_fy"][fy[t]]
        )

    # ===========================================================================
    #                          DISCRETIONARY SPENDING
    # ===========================================================================
    # Blended price index level series using weighted percent changes in PGDP and ECI: Private wages
    base_fy["blend"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    alt_fy["blend"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        base_fy["blend"][fy[t]] = base_fy["blend"][fy[t - 1]] * (
            1
            + thumbs["pgdp_wt"][fy[t]]
            * (base_fy["pgdp"][fy[t]] / base_fy["pgdp"][fy[t - 1]] - 1)
            + (1 - thumbs["pgdp_wt"][fy[t]])
            * (base_fy["lswp"][fy[t]] / base_fy["lswp"][fy[t - 1]] - 1)
        )
        alt_fy["blend"][fy[t]] = alt_fy["blend"][fy[t - 1]] * (
            1
            + thumbs["pgdp_wt"][fy[t]]
            * (alt_fy["pgdp"][fy[t]] / alt_fy["pgdp"][fy[t - 1]] - 1)
            + (1 - thumbs["pgdp_wt"][fy[t]])
            * (alt_fy["lswp"][fy[t]] / alt_fy["lswp"][fy[t - 1]] - 1)
        )

    # Effects of actual differences in inflation on budget authority.
    outlays_fy["diffbamerged"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        outlays_fy["diffbamerged"][fy[t]] = thumbs["BA1PI"][fy[t]] * (
            alt_fy["blend"][fy[t]] / base_fy["blend"][fy[t]] - 1
        )

    # Change in new discretionary budget authority via spendout rates
    outlays_fy["delta_disc_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    if toggle_disc_on == 1:
        for t in range(start_index, num_periods):
            for j in range(t, num_periods):
                outlays_fy["delta_disc_fy"][fy[j]] = (
                    outlays_fy["delta_disc_fy"][fy[j]]
                    + thumbs["SPOUT"][fy[start_index + (j - t)]]
                    * outlays_fy["diffbamerged"][fy[t]]
                )

    # ===========================================================================
    #                          Total Primary Outlays
    # ===========================================================================
    # Change in primary outlays (FY, Bil.$)
    outlays_fy["delta_prim_outlays_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        outlays_fy["delta_prim_outlays_fy"][fy[t]] = (
            outlays_fy["delta_disc_fy"][fy[t]]
            + outlays_fy["delta_total_mandatory_fy"][fy[t]]
        )

    # ===========================================================================

    return outlays_cy, outlays_fy, rel_cy, rel_fy


# ===============================================================================
#                                    END
# ===============================================================================
