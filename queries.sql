-- 1. Mediana salarial por categoria de curso, ordenada da maior para a menor
SELECT
    major_category,
    COUNT(*)                              AS n_cursos,
    ROUND(AVG(median), 0)                 AS salario_medio_categoria,
    ROUND(AVG(unemployment_rate) * 100, 2) AS taxa_desemprego_media_pct
FROM majors
GROUP BY major_category
ORDER BY salario_medio_categoria DESC;

-- 2. Disparidade de gênero: participação feminina x salário mediano, cursos STEM
SELECT
    major,
    major_category,
    ROUND(share_women * 100, 1) AS pct_mulheres,
    median                       AS salario_mediano
FROM majors
WHERE is_stem = 1
ORDER BY share_women ASC
LIMIT 10;

-- 3. Top 10 cursos por salário mediano com taxa de emprego acima da média geral
SELECT
    major,
    major_category,
    median AS salario_mediano,
    ROUND(employment_rate * 100, 1) AS taxa_emprego_pct
FROM majors
WHERE employment_rate > (SELECT AVG(employment_rate) FROM majors)
ORDER BY median DESC
LIMIT 10;

-- 4. Comparativo STEM vs não-STEM
SELECT
    is_stem,
    COUNT(*) AS n_cursos,
    ROUND(AVG(median), 0) AS salario_medio,
    ROUND(AVG(share_women) * 100, 1) AS pct_mulheres_media,
    ROUND(AVG(unemployment_rate) * 100, 2) AS desemprego_medio_pct
FROM majors
GROUP BY is_stem;
