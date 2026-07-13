# Purpose: This code computes the effects on revenues
import numpy as np
import pandas as pd


def revenues_func(
    thumbs, base_cy, base_fy, alt_cy, alt_fy, cy, fy, start_index, outlays_fy
):

    num_periods = len(fy)
    revenues_cy = pd.DataFrame([], index=cy)
    revenues_fy = pd.DataFrame([], index=fy)
    rel_fy = pd.DataFrame([], index=fy)

    # ===========================================================================
    #                              INDIVIDUAL TAXES
    # ===========================================================================
    # The macroeconomic feedback on individual income tax liabilities come from ten separate components:
    # 	      	(1) Individual Taxes: wages and salaries
    # 	      	(2) Individual Taxes: monetary interest income
    # 	      	(3) Individual Taxes: interest receipts on owner occupied housing
    # 	      	(4) Individual Taxes: dividend income
    # 	      	(5) Individual Taxes: capital gains
    # 	      	(6) Individual Taxes: proprietors' income & S corporation profits
    # 	      	(7) Individual Taxes: employer sponsored insurance
    # 	      	(8) Individual Taxes: Pensions and IRAs
    # 	      	(9) Individual Taxes: price indexing
    # 	      	(10) Individual Taxes: employment
    # ===========================================================================

    # ===========================================================================
    #                     INDIVIDUAL TAXES: Wages and Salaries
    # ===========================================================================
    # Change in personal income tax liabilities (Bil.$)
    revenues_cy["delta_ind_wsd_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_wsd_liab"][cy[t]] = thumbs["RTPWSD"][fy[t]] * (
            alt_cy["wsd"][cy[t]] - base_cy["wsd"][cy[t]]
        )

    # Change in personal income tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_wsd_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_wsd_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_wsd_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_wsd_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                   INDIVIDUAL TAXES: Monetary Interest Income
    # ===========================================================================
    # Change in interest income tax liabilities (Bil.$)
    revenues_cy["delta_ind_interest_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        revenues_cy["delta_ind_interest_liab"][cy[t]] = thumbs["PERSMONINT"][fy[t]] * (
            alt_cy["yintperximp"][cy[t]] - base_cy["yintperximp"][cy[t]]
        )

    # Change in interest income tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_interest_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_interest_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_interest_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_interest_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #           INDIVIDUAL TAXES: Interest receipts on Owner Occupied Housing
    # ===========================================================================
    # Change in mortgage interest deductions (Bil.$)
    revenues_cy["delta_ind_mortgage_interest_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index, num_periods):
        revenues_cy["delta_ind_mortgage_interest_liab"][cy[t]] = thumbs["RTPMORT"][
            fy[t]
        ] * (alt_cy["mortipay"][cy[t]] - base_cy["mortipay"][cy[t]])

    # Change in mortgage interest deductions (FY, Bil.$)
    revenues_fy["delta_ind_mortgage_interest_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_mortgage_interest_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_mortgage_interest_liab"][cy[t - 1]] + thumbs[
            "ind_fy_wt"
        ][
            fy[t]
        ] * revenues_cy[
            "delta_ind_mortgage_interest_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                     INDIVIDUAL TAXES: Dividend Income
    # ===========================================================================
    # Change in personal dividend income tax liabilities (Bil.$)
    revenues_cy["delta_ind_dividend_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_dividend_liab"][cy[t]] = thumbs["RTPDIV"][fy[t]] * (
            alt_cy["divxper"][cy[t]] - base_cy["divxper"][cy[t]]
        )

    # Change in personal dividend income tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_dividend_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_dividend_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_dividend_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_dividend_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                     INDIVIDUAL TAXES: Capital Gains
    # ===========================================================================
    # Change in capital gains tax liabilities (Bil.$)
    revenues_cy["delta_ind_capital_gains_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_capital_gains_liab"][cy[t]] = thumbs["RTPGDPIND"][
            fy[t]
        ] * (alt_cy["gdp"][cy[t]] - base_cy["gdp"][cy[t]])

    # Change in capital gains tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_capital_gains_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_capital_gains_liab_fy"][fy[t]] = (
            1 - thumbs["cg_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_capital_gains_liab"][cy[t - 1]] + thumbs["cg_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_capital_gains_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #         INDIVIDUAL TAXES: Proprietors' Income & S Corporation Profits
    # ===========================================================================
    # Change in proprietors' income tax liabilities (Bil.$)
    revenues_cy["delta_ind_proprietors_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_proprietors_liab"][cy[t]] = thumbs["RTPYENT"][fy[t]] * (
            alt_cy["yentadj"][cy[t]] - base_cy["yentadj"][cy[t]]
        )

    # Change in proprietors' income tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_proprietors_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_proprietors_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_proprietors_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_proprietors_liab"
        ][
            cy[t]
        ]

    # Change in S corporation tax liabilities (Bil.$)
    revenues_cy["delta_ind_chapter_S_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_chapter_S_liab"][cy[t]] = (
            thumbs["RTCS"][fy[t]]
            * thumbs["SCORPPROPRATIO"][fy[t]]
            * (
                (
                    alt_cy["zbadj"][cy[t]]
                    - alt_cy["zbadjxm"][cy[t]]
                    + alt_cy["yentadj"][cy[t]]
                )
                - (
                    base_cy["zbadj"][cy[t]]
                    - base_cy["zbadjxm"][cy[t]]
                    + base_cy["yentadj"][cy[t]]
                )
            )
        )

    # Change in S corporation tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_chapter_S_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_chapter_S_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_chapter_S_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_chapter_S_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #              INDIVIDUAL TAXES: Employer Sponsored Insurance
    # ===========================================================================
    # Change in individual ESI tax liabilities (Bil.$)
    revenues_cy["delta_ind_esi_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_esi_liab"][cy[t]] = thumbs["ESI_IND"][fy[t]] * (
            alt_cy["ghiq"][cy[t]] - base_cy["ghiq"][cy[t]]
        )

    # Change in social insurance ESI tax liabilities (Bil.$)
    revenues_cy["delta_esi_soc_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_esi_soc_liab"][cy[t]] = thumbs["ESI_SOC"][fy[t]] * (
            alt_cy["ghiq"][cy[t]] - base_cy["ghiq"][cy[t]]
        )

    # Change in individual ESI tax liabilities (FY, Bil.$)
    revenues_fy["delta_ind_esi_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_esi_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_ind_esi_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_ind_esi_liab"
        ][
            cy[t]
        ]

    # Change in social insurance ESI tax liabilities (FY, Bil.$). NOTE: This is actually included in Social Insurance taxes below.
    revenues_fy["delta_esi_soc_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_esi_soc_liab_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_esi_soc_liab"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_esi_soc_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                   INDIVIDUAL TAXES: Pensions and IRAs
    # ===========================================================================
    # Taxes on pensions and IRAs (CY)
    revenues_cy["tax_pen_IRAs"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        revenues_cy["tax_pen_IRAs"][cy[t]] = (
            thumbs["MR_PEN_IRAS"][fy[t]]
            * (
                thumbs["IRA_ACC"][fy[t]]
                + thumbs["DEF_CONT"][fy[t]]
                + thumbs["DEF_BEN"][fy[t]] / 2
            )
            * (alt_cy["gdp"][cy[t]] / base_cy["gdp"][cy[t]] - 1)
        )

    # Taxes on pensions and IRAs (FY)
    revenues_fy["tax_pen_IRAs_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["tax_pen_IRAs_fy"][fy[t]] = (
            1 - thumbs["pension_fy_wt"][fy[t]]
        ) * revenues_cy["tax_pen_IRAs"][cy[t - 1]] + thumbs["pension_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "tax_pen_IRAs"
        ][
            cy[t]
        ]

    # Approximation of the revenues from SS benefits, pensions and IRAs (indexed entitlements)
    revenues_fy["ind_ss_rev_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["ind_ss_rev_fy"][fy[t]] = (
            thumbs["INDTAXCOLA"][fy[t]] * outlays_fy["delta_cola_wages_fy"][fy[t]]
            + revenues_fy["tax_pen_IRAs_fy"][fy[t]]
        )

    # ===========================================================================
    #                    INDIVIDUAL TAXES: Price Indexing
    # ===========================================================================
    # Total tax base
    base_cy["taxbase"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    alt_cy["taxbase"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        base_cy["taxbase"][cy[t]] = (
            base_cy["wsd"][cy[t]]
            + base_cy["yintper"][cy[t]]
            + base_cy["divxper"][cy[t]]
            + base_cy["yentadj"][cy[t]]
            + base_cy["yrentadj"][cy[t]]
        )
        alt_cy["taxbase"][cy[t]] = (
            alt_cy["wsd"][cy[t]]
            + alt_cy["yintper"][cy[t]]
            + alt_cy["divxper"][cy[t]]
            + alt_cy["yentadj"][cy[t]]
            + alt_cy["yrentadj"][cy[t]]
        )

    # Chained CPIU relative to baseline levels
    rel_fy["cpiuch_fy_pct_diff"] = pd.DataFrame(np.ones((num_periods)), index=fy)
    for t in range(0, num_periods):
        rel_fy["cpiuch_fy_pct_diff"][fy[t]] = 100 * (
            alt_fy["cpiuch"][fy[t]] / base_fy["cpiuch"][fy[t]] - 1
        )

    # Change in the inflation adjustment (Bil.$)
    revenues_cy["delta_liab_adj"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_liab_adj"][cy[t]] = (
            thumbs["INFLELAST"][fy[t]]
            * base_cy["taxbase"][cy[t]]
            * rel_fy["cpiuch_fy_pct_diff"][fy[t - 1]]
        )

    # Change in the inflation adjustment (FY, Bil. $)
    revenues_fy["delta_liab_adj_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_liab_adj_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["delta_liab_adj"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_liab_adj"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                 INDIVIDUAL TAXES: Employment
    # ===========================================================================
    # Effect of a change in employment on individual taxes (Bil.$)
    revenues_cy["delta_ind_employ"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    revenues_cy["delta_ind_lf"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_employ"][cy[t]] = thumbs["UNEMPLOYFACTOR"][fy[t]] * (
            alt_cy["ruc"][cy[t]] - base_cy["ruc"][cy[t]]
        )
        revenues_cy["delta_ind_lf"][cy[t]] = (
            thumbs["LFFACTOR"][fy[t]]
            * ((alt_cy["lc"][cy[t]] / base_cy["lc"][cy[t]]) - 1)
            * 100
        )

    # Effect of a change in employment on individual taxes (FY, Bil.$)
    revenues_fy["delta_ind_employ_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_employ_fy"][fy[t]] = (1 - thumbs["ind_fy_wt"][fy[t]]) * (
            revenues_cy["delta_ind_employ"][cy[t - 1]]
            + revenues_cy["delta_ind_lf"][cy[t - 1]]
        ) + thumbs["ind_fy_wt"][fy[t]] * (
            revenues_cy["delta_ind_employ"][cy[t]] + revenues_cy["delta_ind_lf"][cy[t]]
        )

    # ===========================================================================
    #                         SOCIAL INSURANCE TAXES
    # ===========================================================================
    # Social insurance taxes fund specific programs such as Social Security's Old-Age, Survivors, and Disability Insurance (OASDI), Medicare Part A, and unemployment:
    # 	      	(1) Social Insurance Taxes: Federal Insurance Contributions Act (FICA)
    # 	        (2) Social Insurance Taxes: Self-Employment Contributions Act (SECA)
    # 		    (3) Social Insurance Taxes: Federal Unemployment Tax Act (FUTA)
    # ===========================================================================

    # ===========================================================================
    #                        Social Insurance Taxes: FICA
    # ===========================================================================
    # Change in FICA tax liabilities resulting from a change in wages and salaries (CY)
    revenues_cy["delta_wsd_fica_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_wsd_fica_liab"][cy[t]] = thumbs["RTWWSD"][fy[t]] * (
            alt_cy["wsd"][cy[t]] - base_cy["wsd"][cy[t]]
        )

    # Change in FICA tax liabilities resulting from a change in wages and salaries (FY)
    revenues_fy["delta_wsd_fica_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_wsd_fica_liab_fy"][fy[t]] = (
            1 - thumbs["fica_fy_wt"][fy[t]]
        ) * revenues_cy["delta_wsd_fica_liab"][cy[t - 1]] + thumbs["fica_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_wsd_fica_liab"
        ][
            cy[t]
        ]

    # Adjusted taxmax for change in new average wage per worker (CY)
    revenues_cy["taxmaxfr"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["taxmaxfr"][cy[t]] = (
            1000
            * thumbs["TAXMAXFICA"][fy[t]]
            * (
                (alt_cy["wsd"][cy[t - 2]] / alt_cy["ehhc"][cy[t - 2]])
                - (base_cy["wsd"][cy[t - 2]] / base_cy["ehhc"][cy[t - 2]])
            )
        )

    # Adjusted taxmax for change in new average wage per worker (FY)
    revenues_fy["taxmaxfy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["taxmaxfy"][fy[t]] = (
            1 - thumbs["fica_fy_wt"][fy[t]]
        ) * revenues_cy["taxmaxfr"][cy[t - 1]] + thumbs["fica_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "taxmaxfr"
        ][
            cy[t]
        ]

    # Change in FICA tax liabilities resulting from the change in employment (CY)
    revenues_cy["delta_employ_fica_liab"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    revenues_cy["delta_lf_fica_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_employ_fica_liab"][cy[t]] = thumbs["UNEMPLOYFICA"][fy[t]] * (
            alt_cy["ruc"][cy[t]] - base_cy["ruc"][cy[t]]
        )
        revenues_cy["delta_lf_fica_liab"][cy[t]] = (
            100
            * thumbs["LFFICA"][fy[t]]
            * ((alt_cy["lc"][cy[t]] / base_cy["lc"][cy[t]]) - 1)
        )

    # Change in FICA tax liabilities resulting from the change in employment (FY)
    revenues_fy["delta_employ_fica_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_employ_fica_liab_fy"][fy[t]] = (
            1 - thumbs["fica_fy_wt"][fy[t]]
        ) * (
            revenues_cy["delta_employ_fica_liab"][cy[t - 1]]
            + revenues_cy["delta_lf_fica_liab"][cy[t - 1]]
        ) + thumbs[
            "fica_fy_wt"
        ][
            fy[t]
        ] * (
            revenues_cy["delta_employ_fica_liab"][cy[t]]
            + revenues_cy["delta_lf_fica_liab"][cy[t]]
        )

    # Change in FICA tax liabilities (Bil.$)
    revenues_cy["delta_soc_fica_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_soc_fica_liab"][cy[t]] = (
            revenues_cy["delta_wsd_fica_liab"][cy[t]]
            + revenues_cy["taxmaxfr"][cy[t]]
            + revenues_cy["delta_employ_fica_liab"][cy[t]]
            + revenues_cy["delta_lf_fica_liab"][cy[t]]
            + revenues_cy["delta_esi_soc_liab"][cy[t]]
        )

    # Change in FICA tax liabilities (FY, Bil.$)
    revenues_fy["delta_soc_fica_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_soc_fica_liab_fy"][fy[t]] = (
            1 - thumbs["fica_fy_wt"][fy[t]]
        ) * revenues_cy["delta_soc_fica_liab"][cy[t - 1]] + thumbs["fica_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_soc_fica_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                        Social Insurance Taxes: SECA
    # ===========================================================================
    # Change in SECA tax liabilities (Bil.$)
    revenues_cy["delta_soc_seca_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_soc_seca_liab"][cy[t]] = thumbs["RTWYENT"][fy[t]] * (
            alt_cy["yentadj"][cy[t]] - base_cy["yentadj"][cy[t]]
        )

    # Change in SECA tax liabilities (FY, Bil.$)
    revenues_fy["delta_soc_seca_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_soc_seca_liab_fy"][fy[t]] = (
            1 - thumbs["seca_fy_wt"][fy[t]]
        ) * revenues_cy["delta_soc_seca_liab"][cy[t - 1]] + thumbs["seca_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_soc_seca_liab"
        ][
            cy[t]
        ]

    # Change in Social Security tax liabilities (Bil.$)
    revenues_cy["delta_soc_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_soc_liab"][cy[t]] = (
            revenues_cy["delta_soc_fica_liab"][cy[t]]
            + revenues_cy["delta_soc_seca_liab"][cy[t]]
        )

    # Change in Social Security tax liabilities (FY, Bil.$)
    revenues_fy["delta_soc_liab_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_soc_liab_fy"][fy[t]] = (
            revenues_fy["delta_soc_fica_liab_fy"][fy[t]]
            + revenues_fy["delta_soc_seca_liab_fy"][fy[t]]
        )

    # ===========================================================================
    #                        Social Insurance Taxes: FUTA
    # ===========================================================================
    # Change in UI Tax Receipts (Bil.$)
    revenues_fy["delta_ind_ui_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for i in range(start_index, num_periods):
        for t in range(i, num_periods):
            revenues_fy["delta_ind_ui_liab_fy"][fy[t]] = (
                revenues_fy["delta_ind_ui_liab_fy"][fy[t]]
                + thumbs["PAYBAK"][fy[start_index + (t - i)]]
                * outlays_fy["delta_ui_fy"][fy[i]]
            )

    # ===========================================================================
    #                           OTHER TAXES
    # ===========================================================================
    # The budgetary feedback from other sources is comprised of:
    # 		(1) Other Taxes: Federal Reserve Remittances
    # 		(2) Other Taxes: Customs
    # 		(3) Other Taxes: Estate and Gift Taxes
    # 		(4) Other Taxes: Excise Taxes
    # ===========================================================================

    # ===========================================================================
    #                       OTHER TAXES: Federal Reserve Remittances
    # ===========================================================================
    # The level change in the FFR in percentage points (FY)
    revenues_fy["rmfedfunds_fy_gap"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["rmfedfunds_fy_gap"][fy[t]] = (
            alt_cy["rmff"][cy[t]] - base_cy["rmff"][cy[t]]
        )

    # The level change in the 10-year rate in percentage points (CY)
    revenues_cy["r10yr_gap"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["r10yr_gap"][cy[t]] = (
            alt_cy["r10yr"][cy[t]] - base_cy["r10yr"][cy[t]]
        )

    # The percentage point change in the CPI-U growth rates (CY)
    revenues_cy["cpiu_gap"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["cpiu_gap"][cy[t]] = 100 * (
            (alt_cy["cpiu"][cy[t]] / alt_cy["cpiu"][cy[t - 1]] - 1)
            - (base_cy["cpiu"][cy[t]] / base_cy["cpiu"][cy[t - 1]] - 1)
        )

    # Remittnaces from Interest Rate Changes
    revenues_cy["delta_remit_int"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    count = 0
    for i in range(start_index, num_periods):
        for t in range(i, num_periods):
            thumb_name = "FED_REMIT_INT" + str(count)
            revenues_cy["delta_remit_int"][cy[t]] = (
                revenues_cy["delta_remit_int"][cy[t]]
                + thumbs[thumb_name][fy[t]] * revenues_cy["r10yr_gap"][cy[i]]
            )
        count = count + 1

    # Remittnaces from Inflation Changes
    revenues_cy["delta_remit_cpiu"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    count = 0
    for i in range(start_index, num_periods):
        for t in range(i, num_periods):
            thumb_name = "FED_REMIT_CPIU" + str(count)
            revenues_cy["delta_remit_cpiu"][cy[t]] = (
                revenues_cy["delta_remit_cpiu"][cy[t]]
                + thumbs[thumb_name][fy[t]] * revenues_cy["cpiu_gap"][cy[i]]
            )
        count = count + 1

    # Change in Federal Reserve asset revenues from a change in interest rates (10-year rate) and inflation (CPI-U)
    revenues_fy["delta_frbrev_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_frbrev_fy"][fy[t]] = (
            revenues_cy["delta_remit_int"][cy[t]]
            + revenues_cy["delta_remit_cpiu"][cy[t]]
        )

    # Change in Federal Reserve outlays (from asset liabilities) from a change in interest rates (FFR)
    revenues_fy["delta_frbout_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_frbout_fy"][fy[t]] = (
            thumbs["FED_LIAB"][fy[t]] * revenues_fy["rmfedfunds_fy_gap"][fy[t]] / 100
        )

    # Net Profits of the Federal Reserve
    revenues_fy["fed_net_profits"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["fed_net_profits"][fy[t]] = (
            revenues_fy["delta_frbrev_fy"][fy[t]]
            - revenues_fy["delta_frbout_fy"][fy[t]]
        )

    # Net Change in Federal Reserve remittances to the Treasury from a change in interest rates (FFR)
    revenues_fy["delta_frb_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_frb_fy"][fy[t]] = revenues_fy["fed_net_profits"][fy[t]]

    # ===========================================================================
    #                                  OTHER TAXES: Customs
    # ===========================================================================
    # Change in Customs Duties (Bil.$)
    revenues_cy["delta_imports"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index, num_periods):
        revenues_cy["delta_imports"][cy[t]] = thumbs["CUSTOMS"][fy[t]] * (
            (alt_cy["mgc"][cy[t]] - alt_cy["mgpet"][cy[t]])
            - (base_cy["mgc"][cy[t]] - base_cy["mgpet"][cy[t]])
        )

    # Change in Customs Duties (FY, Bil.$)
    revenues_fy["delta_imports_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_imports_fy"][fy[t]] = (
            1 - thumbs["duties_fy_wt"][fy[t]]
        ) * revenues_cy["delta_imports"][cy[t - 1]] + thumbs["duties_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_imports"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                            OTHER TAXES: Estate and Gift Taxes
    # ===========================================================================
    # Change in estate and gift tax liabilities (Bil.$)
    revenues_cy["delta_eg_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        if alt_cy["gdp"][cy[t]] > base_cy["gdp"][cy[t]]:
            revenues_cy["delta_eg_liab"][cy[t]] = thumbs["EAGMORE"][fy[t]] * (
                alt_cy["gdp"][cy[t]] - base_cy["gdp"][cy[t]]
            )
        else:
            revenues_cy["delta_eg_liab"][cy[t]] = thumbs["EAGLESS"][fy[t]] * (
                alt_cy["gdp"][cy[t]] - base_cy["gdp"][cy[t]]
            )

    # Change in estate and gift tax liabilities (FY, Bil.$)
    revenues_fy["delta_eg_liab_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_eg_liab_fy"][fy[t]] = revenues_cy["delta_eg_liab"][
            cy[t - 1]
        ].copy()

    # ===========================================================================
    #                               OTHER TAXES: Excise Taxes
    # ===========================================================================
    # Change in excise tax liabilities (Bil.$)
    revenues_cy["delta_excise_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_excise_liab"][cy[t]] = thumbs["EXCISEGDP"][fy[t]] * (
            alt_cy["gdp"][cy[t]] - base_cy["gdp"][cy[t]]
        )

    # Change in excise tax liabilities (FY, Bil.$)
    revenues_fy["delta_excise_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index - 1, num_periods):
        revenues_fy["delta_excise_liab_fy"][fy[t]] = (
            thumbs["EXCISEGDP"][fy[t]]
            / 10
            * (alt_fy["gdp"][fy[t]] - base_fy["gdp"][fy[t]])
        )

    # ===========================================================================
    #                           CORPORATE TAXES
    # ===========================================================================
    # The budgetary feedback from corporate tax liabilities is comprised of four parts:
    # 		(1) Corporate Taxes: domestic profits
    # 		(2) Corporate Taxes: S corporate profits
    # 		(3) Corporate Taxes: rest of the world profits
    # 		(4) Corporate Taxes: gross domestic product
    # ===========================================================================

    # ===========================================================================
    #                    CORPORATE TAXES: Domestic Profits
    # ===========================================================================
    # Domestic corporate tax liablilities without GDP and potential GDP effects (CY).
    revenues_cy["delta_corp_liabo"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_corp_liabo"][cy[t]] = thumbs["RTCZB"][fy[t]] * (
            (alt_cy["zb"][cy[t]] - alt_cy["zbadjxm"][cy[t]])
            - (base_cy["zb"][cy[t]] - base_cy["zbadjxm"][cy[t]])
            - revenues_fy["delta_frb_fy"][fy[t]]
        )

    # Domestic corporate tax liablilities without GDP and potential GDP effects (FY)
    revenues_fy["delta_corp_liabo_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_corp_liabo_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["delta_corp_liabo"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_corp_liabo"
        ][
            cy[t]
        ]

    # ===========================================================================
    #               CORPORATE TAXES: S Corporate Profits
    # ===========================================================================
    # The portion of corporate taxes from S corps (part of individual taxes) (CY)
    revenues_cy["chapter_Scorp_off"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["chapter_Scorp_off"][cy[t]] = (
            (-1)
            * (thumbs["SCORPIFCCORP"][fy[t]] / thumbs["RTCS"][fy[t]])
            * revenues_cy["delta_ind_chapter_S_liab"][cy[t]]
        )

    # The portion of corporate taxes from S corps (part of individual taxes) (FY)
    revenues_fy["chapter_Scorp_off_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["chapter_Scorp_off_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["chapter_Scorp_off"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "chapter_Scorp_off"
        ][
            cy[t]
        ]

    # Change in the S corp base (CY)
    revenues_cy["Scorp_base"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["Scorp_base"][cy[t]] = thumbs["SCORPPROPRATIO"][fy[t]] * (
            (alt_cy["yentadj"][cy[t]] - base_cy["yentadj"][cy[t]])
            + (alt_cy["zbadj"][cy[t]] - base_cy["zbadj"][cy[t]])
            - (alt_cy["zbadjxm"][cy[t]] - base_cy["zbadjxm"][cy[t]])
        )

    # Change in corporate taxes for s corporations (CY)
    revenues_cy["Scorp_corp"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["Scorp_corp"][cy[t]] = (
            (-1) * thumbs["SCORPIFCCORP"][fy[t]] * revenues_cy["Scorp_base"][cy[t]]
        )

    # Change in corporate taxes for s corporations (FY)
    revenues_fy["Scorp_corp_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["Scorp_corp_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["Scorp_corp"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "Scorp_corp"
        ][
            cy[t]
        ]

    # Change in individual income taxes for s corporations (CY)
    revenues_cy["Scorp_ind"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["Scorp_ind"][cy[t]] = (
            thumbs["RTCS"][fy[t]] * revenues_cy["Scorp_base"][cy[t]]
        )

    # Change in  individual income taxes for s corporations (FY) 
    revenues_fy["Scorp_ind_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["Scorp_ind_fy"][fy[t]] = (
            1 - thumbs["ind_fy_wt"][fy[t]]
        ) * revenues_cy["Scorp_ind"][cy[t - 1]] + thumbs["ind_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "Scorp_ind"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                 CORPORATE TAXES: Rest of the World Profits
    # ===========================================================================
    # The effect of rest-of-world profits on corporate tax liabilites (CY)
    revenues_cy["delta_corp_row_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_corp_row_liab"][cy[t]] = thumbs["RTCROW"][fy[t]] * (
            alt_cy["zbadjxm"][cy[t]] - base_cy["zbadjxm"][cy[t]]
        )

    # The effect of rest-of-world profits on corporate tax liabilites (FY)
    revenues_fy["delta_corp_row_liab_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_corp_row_liab_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["delta_corp_row_liab"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_corp_row_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                   CORPORATE TAXES: Gross Domestic Product
    # ===========================================================================
    # The effect of the change in GDP and potential GDP on corporate profits (CY)
    revenues_cy["delta_corp_gdp_effect"] = pd.DataFrame(
        np.zeros((num_periods)), index=cy
    )
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_corp_gdp_effect"][cy[t]] = thumbs["RTGDPZB"][fy[t]] * (
            alt_cy["gdp"][cy[t]] - base_cy["gdp"][cy[t]]
        ) + thumbs["RTGDPFEZB"][fy[t]] * (
            alt_cy["gdpfe"][cy[t]] - base_cy["gdpfe"][cy[t]]
        )

    # The effect of the change in GDP and potential GDP on corporate profits (FY)
    revenues_fy["delta_corp_gdp_effect_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_corp_gdp_effect_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["delta_corp_gdp_effect"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_corp_gdp_effect"
        ][
            cy[t]
        ]

    # Total change in corporate tax liability, excluding interest rate effects (CY) 
    revenues_cy["delta_corp_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_corp_liab"][cy[t]] = (
            revenues_cy["delta_corp_liabo"][cy[t]]
            + revenues_cy["delta_corp_gdp_effect"][cy[t]]
            + revenues_cy["Scorp_corp"][cy[t]]
            + revenues_cy["delta_corp_row_liab"][cy[t]]
        )

    # Total change in corporate tax liability, excluding interest rate effects (FY, Bil. $)
    revenues_fy["delta_corp_liab_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_corp_liab_fy"][fy[t]] = (
            1 - thumbs["corp_fy_wt"][fy[t]]
        ) * revenues_cy["delta_corp_liab"][cy[t - 1]] + thumbs["corp_fy_wt"][
            fy[t]
        ] * revenues_cy[
            "delta_corp_liab"
        ][
            cy[t]
        ]

    # ===========================================================================
    #                       REVENUES: Total Receipts
    # ===========================================================================
    # Change in total individual income tax liabilities (CY, Bil. $)
    revenues_cy["delta_ind_liab"] = pd.DataFrame(np.zeros((num_periods)), index=cy)
    for t in range(start_index - 1, num_periods):
        revenues_cy["delta_ind_liab"][cy[t]] = (
            revenues_cy["delta_ind_wsd_liab"][cy[t]]
            + revenues_cy["delta_ind_dividend_liab"][cy[t]]
            + revenues_cy["delta_ind_interest_liab"][cy[t]]
            + revenues_cy["delta_ind_proprietors_liab"][cy[t]]
            + revenues_cy["delta_liab_adj"][cy[t]]
            + revenues_cy["delta_ind_employ"][cy[t]]
            + revenues_cy["delta_ind_capital_gains_liab"][cy[t]]
            + revenues_cy["delta_ind_chapter_S_liab"][cy[t]]
            + revenues_cy["delta_ind_mortgage_interest_liab"][cy[t]]
            + revenues_cy["delta_ind_esi_liab"][cy[t]]
        )

    # Change in total individual income tax liabilities (FY, Bil. $)
    revenues_fy["delta_ind_liab_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_ind_liab_fy"][fy[t]] = (
            revenues_fy["delta_ind_wsd_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_dividend_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_interest_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_proprietors_liab_fy"][fy[t]]
            + revenues_fy["delta_liab_adj_fy"][fy[t]]
            + revenues_fy["delta_ind_employ_fy"][fy[t]]
            + revenues_fy["delta_ind_capital_gains_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_chapter_S_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_mortgage_interest_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_esi_liab_fy"][fy[t]]
        )

    # Change in total payroll taxes (FY, Bil.$)
    revenues_fy["delta_payroll_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_payroll_fy"][fy[t]] = (
            revenues_fy["delta_soc_liab_fy"][fy[t]]
            + revenues_fy["delta_ind_ui_liab_fy"][fy[t]]
            + revenues_fy["ind_ss_rev_fy"][fy[t]]
        )

    # Total change in corporate tax liability (FY, Bil. $)
    revenues_fy["delta_corp_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_corp_fy"][fy[t]] = (
            revenues_fy["delta_corp_liab_fy"][fy[t]]
        )

    # Total change in other revenues (FY, Bil. $)
    revenues_fy["delta_total_other_rev_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_total_other_rev_fy"][fy[t]] = (
            revenues_fy["delta_imports_fy"][fy[t]]
            + revenues_fy["delta_eg_liab_fy"][fy[t]]
            + revenues_fy["delta_excise_liab_fy"][fy[t]]
        )

    # Total change in tax revenues (FY, Bil.$)
    revenues_fy["delta_total_rev_fy"] = pd.DataFrame(np.zeros((num_periods)), index=fy)
    for t in range(start_index, num_periods):
        revenues_fy["delta_total_rev_fy"][fy[t]] = (
            revenues_fy["delta_ind_liab_fy"][fy[t]]
            + revenues_fy["delta_corp_fy"][fy[t]]
            + revenues_fy["delta_frb_fy"][fy[t]]
            + revenues_fy["delta_payroll_fy"][fy[t]]
            + revenues_fy["delta_imports_fy"][fy[t]]
            + revenues_fy["delta_eg_liab_fy"][fy[t]]
            + revenues_fy["delta_excise_liab_fy"][fy[t]]
        )

    # Total change in OFF-budget tax revenues (FY, Bil.$). Note: This breaks out revenues into on- and off-budget parts
    revenues_fy["delta_total_off_budget_rev_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_total_off_budget_rev_fy"][fy[t]] = (
            revenues_fy["taxmaxfy"][fy[t]]
            + revenues_fy["delta_employ_fica_liab_fy"][fy[t]]
            + thumbs["socfica_off"][fy[t]]
            * (
                revenues_fy["delta_esi_soc_liab_fy"][fy[t]]
                + revenues_fy["delta_wsd_fica_liab_fy"][fy[t]]
            )
            + thumbs["socsec_off"][fy[t]] * revenues_fy["delta_soc_seca_liab_fy"][fy[t]]
        )

    # Total change in ON-budget tax revenues (FY,Bil.$)
    revenues_fy["delta_total_on_budget_rev_fy"] = pd.DataFrame(
        np.zeros((num_periods)), index=fy
    )
    for t in range(start_index, num_periods):
        revenues_fy["delta_total_on_budget_rev_fy"][fy[t]] = (
            revenues_fy["delta_total_rev_fy"][fy[t]]
            - revenues_fy["delta_total_off_budget_rev_fy"][fy[t]]
        )

    # ===========================================================================

    return revenues_cy, revenues_fy

    # ===========================================================================
    #                                    END
    # ===========================================================================
