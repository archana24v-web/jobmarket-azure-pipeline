# Real-Time Job Market Analytics Pipeline on Azure

> An end-to-end Azure data engineering project that ingests live job-posting data from an API, stores it in a Medallion Architecture data lake, transforms it with Databricks and PySpark, exposes analytics in Synapse, and visualizes hiring trends in Power BI.

---

## Business Problem

Job seekers and recruiters often lack a simple way to see which roles, skills, and locations are trending in near real time. This project solves that by building a repeatable pipeline that turns raw job API data into decision-ready dashboards for role demand, salary ranges, remote-work share, and top skills.

---

## Architecture

```
[Jobs API]
    ↓
[Azure Data Factory]
    ↓
[Azure Data Lake Gen2]
├── bronze (raw JSON)
├── silver (cleaned Delta tables)
└── gold (business-ready aggregates)
    ↓
[Azure Databricks + PySpark]
    ↓
[Azure Synapse Analytics]
    ↓
[Power BI Dashboard]
```

> Architecture follows the Medallion (Bronze / Silver / Gold) pattern widely used in modern lakehouse-style data engineering projects.

---

## Tools Used

| Layer | Tool | Purpose |
|---|---|---|
| Ingestion | Azure Data Factory | Schedule and orchestrate API ingestion jobs |
| Storage | Azure Data Lake Gen2 | Store raw, curated, and aggregated data |
| Processing | Azure Databricks + PySpark | Clean, transform, deduplicate, and aggregate data |
| Lake Format | Delta Lake | ACID-style table operations in bronze/silver/gold flows |
| Query Layer | Azure Synapse Analytics | Create SQL views for analytics consumption |
| BI | Power BI | Build dashboards for hiring insights |

---

## End-to-End Workflow

1. **Extract** — Pull job data daily from a jobs API into Azure Data Lake bronze as raw JSON files.
2. **Transform** — Use Databricks notebooks to flatten nested JSON, standardize salary and location fields, remove duplicates, and write Delta tables to silver.
3. **Model** — Build gold-level aggregates: top skills by city, average salary by role, remote-vs-onsite mix, and role demand trends.
4. **Serve** — Expose curated data through Synapse external tables or views for business reporting.
5. **Visualize** — Connect Power BI to the gold layer or Synapse views to show interactive hiring dashboards.

---

## Key Features

- Daily automated ingestion with Azure Data Factory triggers
- Bronze, silver, gold storage layers using Medallion Architecture
- PySpark transformations for scalable data cleaning and enrichment
- Synapse SQL views for analyst-friendly consumption
- Power BI dashboard for top skills, salary bands, and remote-work trends
- Production-style repository with tests and modular notebooks

---

## Repository Structure

```
jobmarket-azure-pipeline/
├── README.md
├── architecture/
│   └── architecture-diagram.png        # (upload your diagram here)
├── adf/
│   └── pipeline.json
├── notebooks/
│   ├── 01_ingest_bronze.ipynb
│   ├── 02_transform_silver.ipynb
│   └── 03_build_gold.ipynb
├── sql/
│   └── synapse_views.sql
├── powerbi/
│   └── dashboard-overview.png          # (upload your dashboard screenshot here)
├── tests/
│   └── test_transformations.py
└── docs/
    └── sample-output.md
```

---

## Next Build Steps

- [ ] Add CI/CD with GitHub Actions or Azure DevOps
- [ ] Add Terraform or Bicep for infrastructure provisioning
- [ ] Add data quality checks and failure alerting in the orchestration layer
- [ ] Add a dashboard screenshot and architecture image to this README header

---

## Resume Bullets

- Built an end-to-end Azure data pipeline to ingest live job-posting data using Azure Data Factory and store raw data in Azure Data Lake Gen2 bronze tables.
- Developed PySpark transformation workflows in Azure Databricks to cleanse, standardize, and model job-market data into silver and gold Delta Lake layers.
- Created Synapse SQL views and Power BI dashboards to analyze top skills, salary trends, and remote-work patterns for decision-ready reporting.

---

*Built by [@archana24v-web](https://github.com/archana24v-web) | Data Analyst | MS CS @ Auburn University at Montgomery*
