# Digital Adoption and SME Productivity in Egypt

This repository contains code, data, results, and reproducibility materials for a project on digital adoption, managerial practices, productivity, and innovation among small and medium-sized enterprises (SMEs) in Egypt.

## Repository description

This project examines how digital adoption and managerial practices are associated with firm productivity and innovation using Egypt Enterprise Survey data. The empirical workflow combines data cleaning, feature engineering, econometric modeling, and visualization in a reproducible Python-based pipeline.

## Research focus

The study is centered on three main questions:

- Does digital adoption improve firm productivity?
- Do internet disruptions and related constraints reduce firm performance?
- Do stronger managerial practices amplify the benefits of digital adoption?

## Data

The current project documentation indicates that the analysis uses:

- Egypt Enterprise Survey 2025
- Egypt Enterprise Survey 2020, used for robustness analysis

The project data are organized under the `data/` directory.

## Methods

The current workflow includes:

- data cleaning and feature engineering in Python,
- econometric analysis using OLS and Logit models,
- visualization using Matplotlib.

## Project structure

- `code/`: analysis scripts
- `data/`: raw and processed datasets
- `results/`: tables, figures, and model outputs
- `README.md`: project overview and reproducibility notes
- `requirements`: Python package requirements
- `.gitignore`: Git ignore rules

## Tools

This project uses Python and common scientific computing libraries, including:

- pandas
- numpy
- statsmodels
- matplotlib

## Reproducibility

To reproduce the analysis, create a virtual environment, install the required packages, and run the scripts in the `code/` folder.

### 1. Create a virtual environment and install dependencies

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If your project uses a file named `requirements` instead of `requirements.txt`, use:

```powershell
pip install -r requirements
```

### 2. Run the analysis

Run the project scripts from the `code/` directory in the intended workflow order for data preparation, analysis, and figure generation.

## Key findings

The current project notes summarize the main findings as follows:

- digital adoption improves productivity,
- internet disruptions reduce performance,
- managerial practices amplify digital benefits.

## Author

Maha Moussa  
PhD Student, Mathematics & Statistics  
Utah State University

## Notes

This README is written as a clean, repository-facing project overview. Before final publication or sharing, you may want to add:

- the exact names of the main analysis scripts in `code/`,
- a short section describing the main output files in `results/`,
- a formal data and code availability statement if the project accompanies a manuscript.
