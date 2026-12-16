# Customer Loss Prediction (PostgreSQL + Machine Learning)

Bir telekom şirketinin hangi müşterilerinin aboneliğini bırakacağını tahmin eder.
Veri PostgreSQL'de tutulur, model veriyi SQL ile okur ve tahminler tekrar veritabanına yazılır.

![Mimari](architecture.png)

## Dosyalar

| Dosya | Ne yapar |
|---|---|
| `docker-compose.yml` | PostgreSQL 18'i Docker'da çalıştırır |
| `schema.sql` | 3 tabloyu oluşturur: `customers`, `predictions`, `model_results` |
| `load_data.py` | CSV dosyasını `customers` tablosuna yükler |
| `train.py` | Veriyi veritabanından okur, Logistic Regression eğitir, sonuçları veritabanına kaydeder |
| `show_results.sql` | Sonuçları pgAdmin'de görmek için sorgular |

## Kurulum

1. **Docker Desktop**, **Python 3.13** ve **pgAdmin 4** kur.
2. PostgreSQL'i başlat (`customer_db` veritabanı otomatik oluşur):

```bash
docker compose up -d
```

3. Python kütüphanelerini kur:

```bash
pip install -r requirements.txt
```

4. Veri seti `data/customers.csv` olarak repoda var. Yoksa indir (Kaggle: Telco Customer Churn):

```bash
curl -L -o data/customers.csv https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
```

## Çalıştırma

```bash
python load_data.py
python train.py
```

Sonra pgAdmin'de `localhost:5432` adresine bağlan (kullanıcı `postgres`, şifre `postgres`, veritabanı `customer_db`)
ve Query Tool'da `show_results.sql` sorgularını çalıştır.

## Sonuçlar (test seti, 1.409 müşteri)

| Accuracy | Precision | Recall | F1 |
|---|---|---|---|
| 0,741 | 0,508 | 0,791 | 0,619 |
