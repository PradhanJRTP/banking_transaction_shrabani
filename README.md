# Banking Transaction Analytics — Git Practice Project

A small Python + SQL project for practicing Git workflows as a Data Engineer.

## Project flow
1. Read raw transactions from `data/transactions.csv`.
2. Validate required fields and remove duplicate transaction IDs.
3. Standardize dates, amounts, and transaction statuses.
4. Write cleaned data to `data/cleaned_transactions.csv`.
5. Use SQL scripts to create tables and generate business reports.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/etl.py
```

The SQL uses SQLite-compatible syntax. Run it with a SQLite client or Python's sqlite3 module.

## Git practice tasks
- Create a repository and make an initial commit.
- Create `feature/data-validation` and add a validation rule.
- Create `feature/monthly-report` and add a monthly report query.
- Make a change on two branches and practice merging.
- Create a merge conflict in README.md and resolve it.
- Use `git log --oneline --graph --all`.
- Tag a release: `git tag v1.0.0`.
