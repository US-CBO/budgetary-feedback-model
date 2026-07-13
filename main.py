# =======================================================================================
# Purpose: This is the main file for the BFM that imports data and computes the
#          changes on revenues and outlays as well as produces the final output
# Steps:
# 1. Import parameters and data
# 2. Compute the changes in outlays and revenues for alternative
# 3. Compute the changes in net interest costs for alternative
# 4. Compute the changes in total outlays for alternative
# 5. Generate tables for each alternative
# =======================================================================================
import pandas as pd
import numpy as np
import time
from bfm import data_management
from bfm import outlays
from bfm import net_interest_costs
from bfm import results
from bfm import revenues

start_time_all = time.time()
# ===========================================================================
#                              Import Parameters
# ===========================================================================
run_config = data_management.initialize_bfm("config/config.yaml")

# ===========================================================================
#                                Import Data
# ===========================================================================
thumbs, base_q, alt_q, base_cy, base_fy, all_alt_cy, all_alt_fy, alt_name, qrt = (
    data_management.get_data(
        run_config.output_name,
        run_config.start_index,
        run_config.n_lags,
        run_config.cy,
        run_config.fy,
        run_config.n_periods,
        run_config.input_paths,
        run_config.toggle_conv_deficit,
    )
)

# ===========================================================================
#                    Import data frames to store outputs
# ===========================================================================
(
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
) = data_management.initialize_results_objects(all_alt_cy, all_alt_fy, alt_name)


print("=" * 70)
print(" Start Computing the Budgetary Feedback")
print("-" * 70)

# ===========================================================================
#                    Compute the Changes in Primary Outlays
# ===========================================================================

outlays_cy[alt_name], outlays_fy[alt_name], rel_cy[alt_name], rel_fy[alt_name] = (
    outlays.outlays_func(
        thumbs,
        base_cy,
        base_fy,
        alt_cy,
        alt_fy,
        run_config.cy,
        run_config.fy,
        run_config.start_index,
        run_config.toggle_disc_on,
    )
)

# ===========================================================================
#                       Compute the Changes in Revenues
# ===========================================================================

revenues_cy[alt_name], revenues_fy[alt_name] = revenues.revenues_func(
    thumbs,
    base_cy,
    base_fy,
    alt_cy,
    alt_fy,
    run_config.cy,
    run_config.fy,
    run_config.start_index,
    outlays_fy[alt_name],
)

# ===========================================================================
#                  Compute the Changes in Net Interest Costs
# ===========================================================================

outlays_fy[alt_name], all_alt_fy[alt_name] = net_interest_costs.net_int_func(
    thumbs,
    base_cy,
    base_fy,
    alt_cy,
    alt_fy,
    run_config.cy,
    run_config.fy,
    run_config.start_index,
    outlays_fy[alt_name],
    revenues_fy[alt_name],
    run_config.toggle_net_int_opt,
)

# ===========================================================================
#                    Compute the Changes in Total Outlays
# ===========================================================================

(
    all_alt_fy[alt_name],
    outlays_fy[alt_name],
    surplus_debt_fy[alt_name],
    dynamic_score_fy[alt_name],
) = results.total_outlays_and_sum_stats(
    thumbs,
    base_fy,
    alt_fy,
    run_config.fy,
    run_config.start_index,
    outlays_fy[alt_name],
    revenues_fy[alt_name],
)

print(
    "                           Budgetary Feedback Computed                                 "
)
print("-" * 70)

# ===========================================================================
#                                  Save Output
# ===========================================================================
# Get a string of all variables keys
var_names = dir()
num_vars = len(var_names)
data_dict = {}
for i in range(0, num_vars):
    if var_names[i][0] != "_":
        data_dict[var_names[i]] = globals()[var_names[i]]

results.gen_tables(
    base_fy,
    all_alt_fy,
    run_config.fy,
    run_config.start_index,
    outlays_fy,
    revenues_fy,
    surplus_debt_fy,
    alt_name,
    run_config.output_dir,
    run_config.years,
    dynamic_score_fy,
    run_config.n_hist_output,
)

print(
    "                                Tables Generated                                       "
)
print("-" * 70)

end_time_all = time.time()
print(
    "                      TOTAL Run Time = ",
    round(end_time_all - start_time_all, 2),
    " seconds",
)
print("-" * 70)

# ===========================================================================
#                                    END
# ===========================================================================
