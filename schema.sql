DROP TABLE IF EXISTS predictions, model_results, customers;

-- Raw customer data (one row per customer)
CREATE TABLE customers (
    customer_id       VARCHAR(20) PRIMARY KEY,
    gender            VARCHAR(10),
    senior_citizen    BOOLEAN,
    partner           BOOLEAN,
    dependents        BOOLEAN,
    tenure            INTEGER,
    phone_service     BOOLEAN,
    multiple_lines    VARCHAR(30),
    internet_service  VARCHAR(30),
    online_security   VARCHAR(30),
    online_backup     VARCHAR(30),
    device_protection VARCHAR(30),
    tech_support      VARCHAR(30),
    streaming_tv      VARCHAR(30),
    streaming_movies  VARCHAR(30),
    contract          VARCHAR(30),
    paperless_billing BOOLEAN,
    payment_method    VARCHAR(40),
    monthly_charges   NUMERIC(8,2),
    total_charges     NUMERIC(10,2),
    has_left          BOOLEAN          -- target: did the customer leave?
);

-- Model output for every customer
CREATE TABLE predictions (
    customer_id    VARCHAR(20) PRIMARY KEY REFERENCES customers(customer_id),
    probability    NUMERIC(5,4),     -- probability of leaving (0-1)
    predicted_left BOOLEAN,
    created_at     TIMESTAMP DEFAULT now()
);

-- Model performance after each training run
CREATE TABLE model_results (
    id         SERIAL PRIMARY KEY,
    model_name VARCHAR(50),
    accuracy   NUMERIC(5,4),
    precision  NUMERIC(5,4),
    recall     NUMERIC(5,4),
    f1         NUMERIC(5,4),
    created_at TIMESTAMP DEFAULT now()
);

CREATE INDEX idx_predictions_probability ON predictions (probability DESC);
