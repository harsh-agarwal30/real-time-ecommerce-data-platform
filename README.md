# 🚀 Real-Time E-Commerce Streaming Data Platform

A production-inspired real-time data engineering project that simulates an e-commerce order processing pipeline using Apache Kafka, PySpark Structured Streaming, and Delta Lake following the Medallion Architecture (Bronze → Silver → Gold).

---

## 📌 Project Overview

This project simulates a real-world e-commerce platform where customer orders are continuously generated and streamed through a modern data pipeline.

The pipeline performs:

- Real-time data ingestion using Kafka
- Stream processing using Spark Structured Streaming
- Data quality validation and transformation
- Delta Lake Medallion Architecture
- Business-ready analytical tables

---

# 🏗️ Architecture

```text
                  Python Faker
                Order Generator
                       │
                       ▼
                Apache Kafka
                 Topic: orders
                       │
                       ▼
      Spark Structured Streaming
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
     Bronze         Silver         Gold
   Raw Orders   Clean Orders   Aggregated Data
   Delta Lake    Delta Lake      Delta Lake
```

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Data Generation |
| Faker | Synthetic Order Events |
| Apache Kafka | Streaming Platform |
| PySpark | Stream Processing |
| Spark Structured Streaming | Real-time Processing |
| Delta Lake | Storage Layer |
| Docker | Kafka Deployment |
| Git | Version Control |

---

# 📂 Project Structure

```text
ecommerce-streaming-platform/
│
├── producer/
│   ├── kafka_producer.py
│   └── order_generator.py
│
├── spark/
│   ├── bronze_orders.py
│   ├── silver_orders.py
│   ├── gold_orders.py
│   ├── read_bronze.py
│   └── read_silver.py
│
├── schemas/
│   └── schema.py
│
├── configs/
│   └── config.yaml
│
├── docker/
│
├── tests/
│
├── delta/
├── checkpoints/
├── logs/
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Pipeline Flow

## Bronze Layer

- Reads streaming events from Kafka
- Parses JSON messages
- Writes raw data to Delta Lake

## Silver Layer

- Removes duplicate records
- Filters invalid rows
- Converts timestamps
- Adds derived columns
    - order_date
    - order_hour
    - processing_time

## Gold Layer

Creates business-ready datasets such as:

- Revenue by Category

Additional analytics can be added later.

---

# 📊 Sample Event

```json
{
  "order_id": "ORD10001",
  "customer_id": "CUST103",
  "product_name": "Wireless Mouse",
  "category": "Electronics",
  "quantity": 2,
  "unit_price": 799,
  "total_amount": 1598,
  "payment_method": "UPI",
  "order_status": "Delivered",
  "city": "Bangalore",
  "state": "Karnataka",
  "timestamp": "2026-07-24T18:30:25"
}
```

---

# ▶️ How to Run

### 1. Clone Repository

```bash
git clone <repository-url>
cd ecommerce-streaming-platform
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Kafka

```bash
docker compose -f docker/docker-compose.yml up -d
```

### 5. Start Producer

```bash
python producer/kafka_producer.py
```

### 6. Run Bronze Layer

```bash
python spark/bronze_orders.py
```

### 7. Run Silver Layer

```bash
python spark/silver_orders.py
```

### 8. Run Gold Layer

```bash
python spark/gold_orders.py
```

---

# ✨ Features

- Real-time event generation
- Kafka-based ingestion
- Spark Structured Streaming
- Delta Lake storage
- Bronze/Silver/Gold architecture
- Duplicate removal
- Data validation
- Streaming checkpoints
- Business aggregations

---

# 🚀 Future Enhancements

- Snowflake Integration
- Apache Airflow
- Power BI Dashboard
- Data Quality Checks
- Monitoring & Logging
- Unit Testing
- CI/CD using GitHub Actions
- Kubernetes Deployment

---

# 📚 Learning Outcomes

This project demonstrates practical experience with:

- Streaming Data Pipelines
- Apache Kafka
- Spark Structured Streaming
- Delta Lake
- Medallion Architecture
- Data Engineering Best Practices
- Docker
- Python

---

# 👨‍💻 Author

**Harsh Agarwal**

Data Engineer | Python | PySpark | Kafka | SQL | Delta Lake