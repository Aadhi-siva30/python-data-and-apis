# Python Data & APIs — Sales Analysis Project

A beginner-friendly data analysis application using NumPy, Pandas, Matplotlib, and Seaborn. It loads a sample CSV, cleans records, calculates sales metrics, creates charts and report files, and calls a public demo REST API to process JSON data.

## What's included

- `sales_data.csv` — 100+ fictional sales rows from five Tamil Nadu regions, including a duplicate and missing fields to practise cleaning.
- `data_analysis_app.py` — runnable local application.
- `Module_04_Data_and_APIs.ipynb` — Google Colab/Jupyter notebook with the same workflow and learning notes.
- `requirements.txt` — libraries used by the project.
- `LINKEDIN_DRAFT.md` — editable post draft.

## Run locally

1. Install Python 3.
2. Open Terminal in this folder.
3. Create a virtual environment (optional but recommended):
   - Mac/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
4. Install packages: `python -m pip install -r requirements.txt`
5. Run: `python data_analysis_app.py`
6. Find generated files in `output/`: charts, Markdown report, and category/region CSV summaries.

The app can still analyze the local CSV if the sample API is unavailable. It does not need credentials and does not send the sales CSV to the API.

## Open in Google Colab

1. Go to [Google Colab](https://colab.research.google.com/).
2. Choose **File → Upload notebook** and select `Module_04_Data_and_APIs.ipynb` from this folder.
3. Run cells top-to-bottom with the play button, or choose **Runtime → Run all**.
4. The notebook creates its sample CSV and report in the Colab session. Download files from the Files panel if you need local copies.
5. Use **Share** in Colab to copy the notebook link. Set sharing to the access level requested by your course.

## GitHub upload

Create a public repository named `python-data-and-apis`. Upload this folder's files, commit them, and publish the repository. Add the repository URL and your shared Colab notebook URL to the course submission form.

## Data and API notes

The sales data is fictional and for learning only. The API example uses JSONPlaceholder's public demo posts endpoint. If internet access is unavailable, the app reports that the API could not be reached and still completes the local analysis.
