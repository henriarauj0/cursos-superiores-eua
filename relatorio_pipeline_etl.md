# Relatório — Pipeline ETL: Mercado de trabalho por curso superior (EUA)

Fonte: FiveThirtyEight — *The Economic Guide To Picking A College Major*.

Total de registros processados: **172**

## 1. Mediana salarial por categoria de curso, ordenada da maior para a menor

| major_category                      |   n_cursos |   salario_medio_categoria |   taxa_desemprego_media_pct |
|:------------------------------------|-----------:|--------------------------:|----------------------------:|
| Engineering                         |         29 |                     57383 |                        6.33 |
| Business                            |         13 |                     43538 |                        7.11 |
| Computers & Mathematics             |         11 |                     42745 |                        8.43 |
| Law & Public Policy                 |          5 |                     42200 |                        9.08 |
| Physical Sciences                   |         10 |                     41890 |                        4.65 |
| Social Science                      |          9 |                     37344 |                        9.57 |
| Health                              |         12 |                     36825 |                        6.59 |
| Biology & Life Science              |         14 |                     36421 |                        6.09 |
| Industrial Arts & Consumer Services |          7 |                     36343 |                        4.81 |
| Agriculture & Natural Resources     |          9 |                     35111 |                        5.18 |
| Interdisciplinary                   |          1 |                     35000 |                        7.09 |
| Communications & Journalism         |          4 |                     34500 |                        7.55 |
| Arts                                |          8 |                     33063 |                        9.02 |
| Education                           |         16 |                     32350 |                        5.17 |
| Humanities & Liberal Arts           |         15 |                     31913 |                        8.1  |
| Psychology & Social Work            |          9 |                     30100 |                        7.21 |

## 2. Disparidade de gênero: participação feminina x salário mediano, cursos STEM

| major                                       | major_category          |   pct_mulheres |   salario_mediano |
|:--------------------------------------------|:------------------------|---------------:|------------------:|
| MECHANICAL ENGINEERING RELATED TECHNOLOGIES | Engineering             |            7.8 |             40000 |
| MINING AND MINERAL ENGINEERING              | Engineering             |           10.2 |             75000 |
| NAVAL ARCHITECTURE AND MARINE ENGINEERING   | Engineering             |           10.7 |             70000 |
| MECHANICAL ENGINEERING                      | Engineering             |           12   |             60000 |
| PETROLEUM ENGINEERING                       | Engineering             |           12.1 |            110000 |
| AEROSPACE ENGINEERING                       | Engineering             |           14   |             60000 |
| NUCLEAR ENGINEERING                         | Engineering             |           14.5 |             65000 |
| METALLURGICAL ENGINEERING                   | Engineering             |           15.3 |             73000 |
| ENGINEERING AND INDUSTRIAL MANAGEMENT       | Engineering             |           17.4 |             44000 |
| MATHEMATICS AND COMPUTER SCIENCE            | Computers & Mathematics |           17.9 |             42000 |

## 3. Top 10 cursos por salário mediano com taxa de emprego acima da média geral

| major                                     | major_category          |   salario_mediano |   taxa_emprego_pct |
|:------------------------------------------|:------------------------|------------------:|-------------------:|
| PETROLEUM ENGINEERING                     | Engineering             |            110000 |               84.5 |
| MINING AND MINERAL ENGINEERING            | Engineering             |             75000 |               84.7 |
| CHEMICAL ENGINEERING                      | Engineering             |             65000 |               79.7 |
| ASTRONOMY AND ASTROPHYSICS                | Physical Sciences       |             62000 |               85.2 |
| MECHANICAL ENGINEERING                    | Engineering             |             60000 |               83.8 |
| ENGINEERING MECHANICS PHYSICS AND SCIENCE | Engineering             |             58000 |               83.5 |
| INDUSTRIAL AND MANUFACTURING ENGINEERING  | Engineering             |             57000 |               82.3 |
| ARCHITECTURAL ENGINEERING                 | Engineering             |             54000 |               91.1 |
| COURT REPORTING                           | Law & Public Policy     |             54000 |               81   |
| COMPUTER SCIENCE                          | Computers & Mathematics |             53000 |               79.6 |

## 4. Comparativo STEM vs não-STEM

|   is_stem |   n_cursos |   salario_medio |   pct_mulheres_media |   desemprego_medio_pct |
|----------:|-----------:|----------------:|---------------------:|-----------------------:|
|         0 |         96 |           35294 |                 59   |                   7.11 |
|         1 |         76 |           46118 |                 43.7 |                   6.41 |

