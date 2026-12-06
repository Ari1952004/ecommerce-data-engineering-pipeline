# E-Commerce Sales Data Engineering Pipeline

A production-style end-to-end ETL pipeline built using Python, PostgreSQL, SQL, and Docker to process, validate, and analyze e-commerce sales data.

## Project Overview

This project automates the extraction, transformation, validation, and loading of e-commerce data into a PostgreSQL database. It includes automated data quality checks, rejected-record handling, incremental loading, retry mechanisms, audit logging, and Docker-based deployment.

## Architecture

```text
Raw CSV Data
     |
     v
  Extraction
     |
     v
 Rejected Record Handling
     |
     v
 Transformation
     |
     v
 Data Quality Validation
     |
     v
 PostgreSQL Database
     |
     v
 SQL Analytics & Business KPIs
```

## Technology Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL
- Docker
- Docker Compose
- Git & GitHub

## Key Features

- Automated ETL workflow
- Synthetic e-commerce data generation
- 16 automated data quality checks
- Invalid record detection and rejection
- Incremental database loading
- Duplicate prevention
- Database connection retry mechanism
- Pipeline audit logging
- JSON quality reports
- Docker containerization
- Persistent PostgreSQL storage
- SQL business analytics

## Project Dataset

| Dataset | Records |
|---|---:|
| Customers | 100 |
| Products | 20 |
| Raw Orders | 1,001 |
| Valid Orders | 997 |
| Rejected Orders | 4 |

## Data Quality Results

- Total checks: 16
- Passed: 16
- Failed: 0

## Project Structure

```text
ecommerce-data-engineering-pipeline/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── audit.py
│   ├── config.py
│   ├── logger.py
│   ├── quality_report.py
│   └── reject_handler.py
├── sql/
├── reports/
├── Dockerfile
├── docker-compose.yml
├── generate_data.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ari1952004/ecommerce-data-engineering-pipeline.git
cd ecommerce-data-engineering-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with your PostgreSQL connection settings. Never commit credentials to GitHub.

### 5. Run the pipeline

```bash
python generate_data.py
python main.py
```

## Docker Deployment

Create and configure `.env.docker` with your database environment variables.

Build and start the services:

```bash
docker compose up --build -d
```

Check container status:

```bash
docker compose ps -a
```

View application logs:

```bash
docker compose logs app
```

Stop services:

```bash
docker compose down
```

## SQL Analytics

The project includes SQL queries for:

- Business KPIs
- Monthly revenue analysis
- Customer revenue analysis
- Product performance
- Category performance
- Business analytics views

## Future Enhancements

- Apache Airflow orchestration
- Power BI dashboard integration
- Cloud deployment using AWS or Azure
- Automated CI/CD pipeline
- Real-time data ingestion

## Author

**Ariharapandi M.**

GitHub: https://github.com/Ari1952004

---

If you find this project useful, feel free to explore the repository and share your feedback.


---

## System Architecture

View the complete system architecture:

[Project Architecture Diagram](docs/architecture.md)

## Project Screenshots

### 1. ETL Pipeline Execution
![ETL Pipeline](docs/screenshots/01-etl-pipeline-success.png)

### 2. Data Quality Validation
![Data Quality](docs/screenshots/02-data-quality-checks.png)

### 3. PostgreSQL Database
![PostgreSQL](docs/screenshots/03-postgresql-database.png)

### 4. SQL Monthly Analytics
![SQL Analytics](docs/screenshots/04-sql-monthly-analytics.png)

### 5. Docker Compose Deployment
![Docker Compose](docs/screenshots/05-docker-compose.png)

### 6. GitHub Actions CI
![GitHub Actions](docs/screenshots/06-github-actions-ci.png)

### 7. Docker Hub Image
![Docker Hub](docs/screenshots/07-docker-hub-image.png)

## Docker Hub

Pull the published Docker image:

```bash
docker pull ariharapandi/ecommerce-data-pipeline:v1
```

## GitHub Repository

https://github.com/Ari1952004/ecommerce-data-engineering-pipeline
