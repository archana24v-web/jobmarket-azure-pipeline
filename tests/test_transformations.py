"""
Unit tests for silver-layer PySpark transformation logic.
Run with: pytest tests/test_transformations.py
"""
import pytest
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, lower, to_date


@pytest.fixture(scope="session")
def spark():
    return (
        SparkSession.builder
        .master("local[*]")
        .appName("test_transformations")
        .getOrCreate()
    )


def test_deduplication(spark):
    data = [
        ("1", "Data Engineer", "Acme", "Remote", 80000.0, 120000.0, True, "python,sql", "2026-05-01"),
        ("1", "Data Engineer", "Acme", "Remote", 80000.0, 120000.0, True, "python,sql", "2026-05-01"),  # duplicate
        ("2", "Data Analyst",  "Beta", "NYC",    60000.0,  90000.0, False, "sql,excel",  "2026-05-01"),
    ]
    columns = ["job_id", "job_title", "company", "location",
               "salary_min", "salary_max", "remote", "skills", "posted_date"]
    df = spark.createDataFrame(data, columns)
    df_deduped = df.dropDuplicates(["job_id"])
    assert df_deduped.count() == 2, "Deduplication failed: expected 2 unique records"


def test_null_job_id_filter(spark):
    data = [
        (None,  "Data Engineer", "Acme"),
        ("1",   "Data Analyst",  "Beta"),
    ]
    df = spark.createDataFrame(data, ["job_id", "job_title", "company"])
    df_filtered = df.filter(col("job_id").isNotNull())
    assert df_filtered.count() == 1, "Null filter failed: expected 1 valid record"


def test_lowercase_title(spark):
    data = [("1", "DATA ENGINEER"), ("2", "Data Analyst")]
    df = spark.createDataFrame(data, ["job_id", "job_title"])
    df_clean = df.withColumn("job_title", trim(lower(col("job_title"))))
    titles = [row["job_title"] for row in df_clean.collect()]
    assert all(t == t.lower() for t in titles), "Lowercase normalization failed"


def test_salary_cast(spark):
    data = [("1", "80000", "120000")]
    df = spark.createDataFrame(data, ["job_id", "salary_min", "salary_max"])
    df_cast = df.withColumn("salary_min", col("salary_min").cast("double")) \
                .withColumn("salary_max", col("salary_max").cast("double"))
    row = df_cast.first()
    assert isinstance(row["salary_min"], float), "salary_min should be float"
    assert isinstance(row["salary_max"], float), "salary_max should be float"
