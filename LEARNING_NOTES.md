# Module 04 learning notes — Python Data & APIs

## 1. NumPy

NumPy works with numeric arrays. It can calculate totals, averages, medians, and other statistics efficiently. In this project, `to_numpy()` makes a numeric array from revenue values; `np.sum`, `np.mean`, and `np.median` calculate summary statistics.

## 2. Pandas DataFrames

A DataFrame is a table of rows and columns. `pd.read_csv()` loads CSV files. Use `.head()`, `.info()`, `.describe()`, `.isna().sum()`, and `.duplicated().sum()` to inspect data before analysis.

## 3. Data cleaning

- Normalize column labels and trim spaces from text.
- Convert numeric and date columns to the correct types.
- Remove duplicate order IDs.
- Decide how to handle missing values. This project drops rows missing fields needed for calculation and labels missing category/region as `Unknown`.
- Check for impossible values such as negative units; calculate revenue only after cleaning.

Cleaning choices depend on the meaning of the dataset. Don't automatically fill or delete missing values without deciding what makes sense.

## 4. Grouping and plotting

`groupby()` summarizes records by category, month, or region. Matplotlib and Seaborn turn those summaries into charts. A bar chart compares categories; a line chart shows change across months.

## 5. REST APIs and JSON

An API lets a program request data from another service. `requests.get(url, timeout=15)` sends an HTTP GET request; `raise_for_status()` catches unsuccessful HTTP status codes; `.json()` parses JSON into Python values. Network calls can fail, so handle exceptions and avoid printing secrets. JSONPlaceholder is a demo service, not a source for important or real-time data.

## 6. How to explain this project

1. Load the fictional sales CSV.
2. Clean types, duplicates, and missing values.
3. Add a revenue column (`units × unit_price`).
4. Calculate totals and group summaries with Pandas/NumPy.
5. Plot category and monthly revenue.
6. Request demo post data from a REST API and select useful JSON fields.
7. Save a Markdown report and CSV summaries.

## Key terms

- **CSV:** plain-text tabular data format.
- **DataFrame:** labeled table in Pandas.
- **JSON:** common API data format with objects and lists.
- **Endpoint:** a URL path used to request a particular API resource.
- **HTTP status:** number describing the result of a web request (for example, 200 means success).
