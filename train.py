import pandas as pd
from sqlalchemy import create_engine, text
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DB_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/customer_db"
engine = create_engine(DB_URL)

# 1) Read data from the database (not from CSV)
df = pd.read_sql("SELECT * FROM customers", engine)
print(f"{len(df)} rows read from the database.")

# 2) Preprocessing
df["total_charges"] = df["total_charges"].astype(float)
df["total_charges"] = df["total_charges"].fillna(df["total_charges"].median())  # fill 11 empty values
df["monthly_charges"] = df["monthly_charges"].astype(float)

X = pd.get_dummies(df.drop(columns=["customer_id", "has_left"]), dtype=int)  # text columns -> 0/1 columns
y = df["has_left"].astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()  # normalization
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 3) Train and test the model
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

results = {
    "accuracy": accuracy_score(y_test, y_pred),
    "precision": precision_score(y_test, y_pred),
    "recall": recall_score(y_test, y_pred),
    "f1": f1_score(y_test, y_pred),
}
print("\nTest results:")
for name, value in results.items():
    print(f"  {name:<10} {value:.3f}")

# 4) Predict every customer and write the results back to the database
probability = model.predict_proba(scaler.transform(X))[:, 1]
predictions = pd.DataFrame({
    "customer_id": df["customer_id"],
    "probability": probability.round(4),
    "predicted_left": probability >= 0.5,
})

with engine.begin() as conn:
    conn.execute(text("DELETE FROM predictions"))
    conn.execute(
        text("""INSERT INTO model_results (model_name, accuracy, precision, recall, f1)
                VALUES ('Logistic Regression', :accuracy, :precision, :recall, :f1)"""),
        results,
    )
predictions.to_sql("predictions", engine, if_exists="append", index=False)
print(f"\n{len(predictions)} predictions saved to the database.")

# 5) Show the 10 customers most likely to leave (read back from the database)
top = pd.read_sql(
    """SELECT p.customer_id, p.probability, c.contract, c.tenure, c.monthly_charges
       FROM predictions p JOIN customers c USING (customer_id)
       ORDER BY p.probability DESC LIMIT 10""",
    engine,
)
print("\nTop 10 customers most likely to leave:")
print(top.to_string(index=False))
