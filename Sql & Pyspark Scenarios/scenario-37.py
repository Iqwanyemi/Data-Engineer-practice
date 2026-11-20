name max_card paid_card 
a 3 2
b 2 2 
c 3 1

output 
a 3
b 0 
c 2 
c 3

SELECT name,
       EXPLODE(
           CASE
               WHEN max_card = paid_card THEN ARRAY(0)
               ELSE SEQUENCE(paid_card + 1, max_card)
           END
       ) AS card
FROM card_details;

==================================
to generate number based on specific column:

SELECT name,
       EXPLODE(SEQUENCE(1, max_card)) AS card
FROM card_details;

Input
name	max_card
a	3
b	2
c	3

Output
name	card
a	1
a	2
a	3
b	1
b	2
c	1
c	2
c	3

-===========================================
to find the missing date:
9 Given transaction dates for each ID, write PySpark code to identify missing dates.
Input data
ID txn_date
1 02-10-2026
1 04-10-2026
1 07-10-2026
2 05-11-2026
2 08-11-2026
Expected output:
ID Missing date
1 03-10-2026
1 05-10-2026
1 06-10-2026
2 06-11-2026


WITH date_range AS (
    SELECT
        ID,
        EXPLODE(
            SEQUENCE(
                MIN(txn_date),
                MAX(txn_date)            )
        ) AS missing_date
    FROM transactionsa
    GROUP BY ID
)
SELECT
    d.ID,
    d.missing_date
FROM date_range d
LEFT ANTI JOIN transactionsa t
    ON d.ID = t.ID
    AND d.missing_date = t.txn_date
ORDER BY d.ID, d.missing_date;


Pyspark code:
--------------------
df = df.withColumn(
    "txn_date",
    to_date("txn_date", "dd-MM-yyyy")
)

date_range = df.groupBy("ID").agg(
    explode(
        sequence(
            min("txn_date"),
            max("txn_date"),
            expr("INTERVAL 1 DAY")
        )
    ).alias("missing_date")
)

result = date_range.join(
    df,
    (date_range.ID == df.ID) &
    (date_range.missing_date == df.txn_date),
    "left_anti"
)

result.orderBy("ID", "missing_date").show()
