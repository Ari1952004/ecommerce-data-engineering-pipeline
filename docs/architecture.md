
# E-Commerce Data Engineering Pipeline Architecture

## System Architecture

```mermaid
flowchart TD
    A["Raw CSV Files<br/>Customers, Products, Orders"] --> B["Extract Module"]
    B --> C["Transform Module"]
    C --> D["Data Validation<br/>16 Quality Checks"]

    C --> E["Rejected Record Handler"]
    E --> F["Rejected CSV Records"]

    D --> G{"All Checks Passed?"}
    G -->|Yes| H["Incremental Data Loader"]
    G -->|No| I["Quality Report"]

    H --> J[("PostgreSQL Database")]
    J --> K["SQL Analytics & Views"]

    D --> I
    H --> L["Pipeline Audit"]
    B --> M["Logging System"]
    C --> M
    H --> M

    N["Docker Image"] --> O["Docker Compose"]
    O --> H

    P["GitHub Repository"] --> Q["GitHub Actions CI"]
    Q --> R["Docker Hub"]
```

## Technology Stack

- Python – ETL development
- Pandas – Data transformation
- PostgreSQL – Data warehouse
- SQL – Business analytics
- Docker – Containerization
- Docker Compose – Multi-container orchestration
- GitHub Actions – Continuous Integration
- Docker Hub – Image publishing

## Pipeline Highlights

- 100 customers
- 20 products
- 1,001 source orders
- 997 valid orders
- 4 rejected records
- 16 successful data quality checks
- Incremental database loading
- Retry mechanism and audit logging
