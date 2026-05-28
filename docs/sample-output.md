# Sample Output

This document shows representative outputs from each pipeline layer.

---

## Bronze Layer — Raw JSON Sample

```json
{
  "id": "job_001",
  "title": "Azure Data Engineer",
  "company": "Tech Corp",
  "location": "Seattle, WA",
  "salary_min": 110000,
  "salary_max": 150000,
  "remote": true,
  "skills": "python,pyspark,azure,databricks,sql",
  "posted_date": "2026-05-01"
}
```

---

## Silver Layer — Cleaned Delta Table

| job_id | job_title | company | location | salary_min | salary_max | remote | skills | posted_date |
|---|---|---|---|---|---|---|---|---|
| job_001 | azure data engineer | tech corp | seattle, wa | 110000.0 | 150000.0 | true | python,pyspark,azure,databricks,sql | 2026-05-01 |
| job_002 | data analyst | analytics co | new york, ny | 75000.0 | 95000.0 | false | sql,excel,power bi,tableau | 2026-05-01 |

---

## Gold Layer — Aggregates

### Average Salary by Role

| job_title | avg_salary_min | avg_salary_max | total_postings |
|---|---|---|---|
| azure data engineer | 108000.0 | 148000.0 | 1240 |
| data scientist | 115000.0 | 160000.0 | 987 |
| data analyst | 72000.0 | 96000.0 | 2103 |

### Top Skills

| skill | demand_count |
|---|---|
| python | 4821 |
| sql | 4612 |
| azure | 3890 |
| pyspark | 2740 |
| databricks | 2310 |
| power bi | 1980 |

### Remote vs On-site

| work_type | total_postings | pct_share |
|---|---|---|
| Remote | 5430 | 61.2% |
| On-site | 3441 | 38.8% |

---

## Power BI Dashboard

> Upload a screenshot of your Power BI dashboard to `powerbi/dashboard-overview.png`.
