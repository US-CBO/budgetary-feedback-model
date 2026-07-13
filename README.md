# CBO's Budgetary Feedback Model

The **Budgetary Feedback Model (BFM)** is one of the tools that CBO uses to estimate how changes in the macroeconomy affect the federal budget. The BFM provides a unified framework for quantifying changes in projected revenues and outlays relative to CBO’s baseline budget projections.

The BFM is an approximation of CBO’s broader suite of budget models and is primarily intended for analyzing alternative economic scenarios that represent relatively small deviations from CBO’s baseline projections. The model uses CBO’s baseline economic and budget projections, together with a set of rules of thumb, to estimate the budgetary effects of specified economic scenarios. The BFM builds on earlier work described in CBO’s 2020 working paper, [_A Simplified Model of How Macroeconomic Changes Affect the Federal Budget_](https://www.cbo.gov/publication/55884). Since then, the model has been updated to reflect changes in CBO’s methods and projections and will continue to evolve over time.

The rules of thumb incorporated in the BFM reflect current law and capture how budgetary outcomes typically respond to changes in economic conditions. As a result, the BFM is not intended to capture the effects of policy changes that affect the sensitivity of the tax and spending systems to changes in the economy. In addition, the composition and distribution of changes in income could vary significantly for a given change in the BFM’s inputs. Changes in wages and salaries could be more concentrated in higher- or lower- income groups, which face different tax rates. Similarly, for a given change in profits there could be a greater or lesser degree of deductions for business expenses. Those differences could affect the magnitude or timing of the revenue effect in a way that the BFM does not capture. 

## How to Run the BFM
### 1. Install Anaconda

- Download and install the Anaconda distribution of Python from Anaconda’s official [Installation page](https://docs.anaconda.com/anaconda/install/index.html).

### 2. Download the repository from GitHub using one of the following approaches:

- If you have `git` installed on your computer, you can `clone` a copy of the repository:
  ```bash
  git clone https://github.com/us-cbo/budgetary-feedback-model.git
  ```    
- If you also have a GitHub account, you can `fork` a copy of the repo to your GitHub account and then `clone`:
  ```bash
  git clone https://github.com/<your-GitHub-account-name>/budgetary-feedback-model.git
  ```
- If you do not have git installed on your computer, you can [download a ZIP file](https://github.com/US-CBO/budgetary-feedback-model/archive/refs/heads/main.zip) containing the entire repository from GitHub and unzip it in a local directory.

### 3. Create and activate a virtual environment

- Open Anaconda Prompt and navigate to the directory where the model was cloned or dwonloaded:
  ```bash
  cd path/to/your/copy/of/budgetary-feedback-model
  ```
- Create the virtual environment:
  ```bash
  conda env create -f environment.yaml
  ```
- Activate the virtual environment:
  ```bash
  conda activate bfm_venv
  ```
- When finished, deactivate the virtual environment:
  ```bash
  conda deactivate
  ```

### 4. Run the model

- Name your project (and output file name) using the 'output_name' argument in config.yaml

- Run the main.py program to run the model
  ```bash
  python main.py
  ```

## Key files and directories:

### Input/
- Contains CSV files with the input data needed to run the model. Baseline economic and budgetary projections reflect those published in [_The Budget and Economic Outlook: 2026 to 2036_](https://www.cbo.gov/publication/61882) (February 2026). Economic rules of thumb reflect those published in [_How Changes in Economic Conditions Might Affect the Federal Budget: 2026 to 2036_](https://www.cbo.gov/publication/62257) (April 2026).

### Output/
- Contains two CSV output files- one for budgetary effects and one for economic effects from 2026-2036. Output files also include one year of historical data. 

### config.yaml
- Configuration file used to set parameters and inputs. 

### main.py
- Main entry point for running the model.

## Acknowledgements:
Kyoung Mook Lim maintains and supervises the development of the Budgetary Feedback Model. Natalia Reyes made significant contributions to the model for its public release by restructuring the codebase, and improving the readability of the equations. 

Molly Dahl, Nataniel Frentz, Noah Myerson, Jaeger Nelson, Kevin Perese, and Molly Saunders-Scott provided valuable feedback on the source code and documentation that helped improve the public release. 


## Contact: 
Questions about the code or data in this repository may be directed to CBO’s Office of Communications at
**communications@cbo.gov**. CBO will respond to inquiries as its workload permits.





















 





