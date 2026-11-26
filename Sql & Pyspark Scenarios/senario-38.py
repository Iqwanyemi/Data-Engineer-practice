In BigQuery, `PIVOT` and `UNPIVOT` are used to change the structure of data.

- **PIVOT:** Converts rows into columns.
- **UNPIVOT:** Converts columns into rows.

### **1. PIVOT**

**Input table: sales**

| product | year | amount |
| ------- | ---- | ------ |
| Mobile  | 2024 | 1000   |
| Mobile  | 2025 | 2000   |
| Laptop  | 2024 | 3000   |
| Laptop  | 2025 | 4000   |

```
SELECT *
FROM sales
PIVOT (
    SUM(amount)
    FOR year IN (2024 AS y2024,
                 2025 AS y2025)
);
```

**Output:**

| product | y2024 | y2025 |
| ------- | ----- | ----- |
| Mobile  | 1000  | 2000  |
| Laptop  | 3000  | 4000  |

### **2. UNPIVOT**

**Input table: sales_pivot**

| product | y2024 | y2025 |
| ------- | ----- | ----- |
| Mobile  | 1000  | 2000  |
| Laptop  | 3000  | 4000  |

```
SELECT *
FROM sales_pivot
UNPIVOT (
    amount FOR year IN (y2024, y2025)
);
```

**Output:**

| product | year  | amount |
| ------- | ----- | ------ |
| Mobile  | y2024 | 1000   |
| Mobile  | y2025 | 2000   |
| Laptop  | y2024 | 3000   |
| Laptop  | y2025 | 4000   |

### **Key differences**

| PIVOT                               | UNPIVOT                             |
| ----------------------------------- | ----------------------------------- |
| Rows to columns                     | Columns to rows                     |
| Requires an aggregate function      | No aggregate function required      |
| Used for reporting                  | Used for data transformation        |
| Converts long format to wide format | Converts wide format to long format |

**Note:** UNPIVOT excludes NULL values by default in BigQuery. We can use `UNPIVOT INCLUDE NULLS` to retain them.
