-- ============================================================
-- Synapse Analytics SQL Views
-- JobMarket Azure Pipeline
-- ============================================================

-- View 1: Average salary by job title
CREATE OR REPLACE VIEW gold_salary_by_role AS
SELECT
    job_title,
    ROUND(avg_salary_min, 2) AS avg_salary_min,
    ROUND(avg_salary_max, 2) AS avg_salary_max,
    total_postings
FROM
    OPENROWSET(
        BULK 'https://<your-storage-account>.dfs.core.windows.net/gold/salary_by_role/**',
        FORMAT = 'DELTA'
    ) AS r
ORDER BY total_postings DESC;

-- View 2: Top skills demand
CREATE OR REPLACE VIEW gold_top_skills AS
SELECT
    TRIM(skill) AS skill,
    count AS demand_count
FROM
    OPENROWSET(
        BULK 'https://<your-storage-account>.dfs.core.windows.net/gold/top_skills/**',
        FORMAT = 'DELTA'
    ) AS r
ORDER BY demand_count DESC;

-- View 3: Remote vs onsite share
CREATE OR REPLACE VIEW gold_remote_share AS
SELECT
    CASE WHEN remote = 1 THEN 'Remote' ELSE 'On-site' END AS work_type,
    total_postings,
    ROUND(100.0 * total_postings / SUM(total_postings) OVER (), 1) AS pct_share
FROM
    OPENROWSET(
        BULK 'https://<your-storage-account>.dfs.core.windows.net/gold/remote_share/**',
        FORMAT = 'DELTA'
    ) AS r;
