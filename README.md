# Customer Prediction (PostgreSQL + Machine Learning)

Predicts which telecom customers are likely to leave.
Data is stored in PostgreSQL, the model reads it with SQL, and the predictions are written back to the database.

![Architecture](architecture.png)

## Files

| File | What it does |
|---|---|
| `docker-compose.yml` | Runs PostgreSQL 18 in Docker |
| `schema.sql` | Creates the 3 tables: `customers`, `predictions`, `model_results` |
| `load_data.py` | Loads the CSV into the `customers` table |
| `train.py` | Reads data from the DB, trains Logistic Regression, saves results to the DB |
| `show_results.sql` | Queries to view the results in pgAdmin |

## Setup

1. Install **Docker Desktop**, **Python 3.13** and **pgAdmin 4**.
2. Start PostgreSQL (creates the `customer_db` database automatically):

```bash
docker compose up -d
```

3. Install the Python packages:

```bash
pip install -r requirements.txt
```

4. Download the dataset (Kaggle: Telco Customer Churn) to `data/customers.csv`:

```bash
curl -L -o data/customers.csv https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
```

## Run

```bash
python load_data.py
python train.py
```

Then connect pgAdmin to `localhost:5432` (user `postgres`, password `postgres`, database `customer_db`)
and run `show_results.sql` in the Query Tool to see the results.

## Results (test set, 1,409 customers)

| Accuracy | Precision | Recall | F1 |
|---|---|---|---|
| 0.741 | 0.508 | 0.791 | 0.619 |
