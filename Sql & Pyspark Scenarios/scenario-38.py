A bank wants to identify customers who have made 3 or more consecutive failed transactions to flag potentially suspicious activity.

𝗜𝗻𝗽𝘂𝘁: transactions

txn_id | customer_id | status
101 | C001 | FAILED
102 | C001 | FAILED
103 | C001 | SUCCESS
104 | C001 | FAILED
105 | C001 | FAILED
106 | C001 | FAILED
107 | C001 | FAILED
108 | C002 | FAILED
109 | C002 | SUCCESS
110 | C002 | FAILED

Assume txn_id represents the chronological transaction order.

𝗘𝘅𝗽𝗲𝗰𝘁𝗲𝗱 𝗢𝘂𝘁𝗽𝘂𝘁:

customer_id | consecutive_failures
C001 | 4

𝗤𝘂𝗲𝘀𝘁𝗶𝗼𝗻:

Write a SQL query to identify each customer’s longest consecutive failure streak and return only customers with a streak of 3 or more.

  =====================
  with cte as (select *, row_number() over(partition by user_id order by attempt_id) - row_number() over(partition by user_id,status order by attempt_id) as grp from bronze.login_attempts)
select user_id from cte where status ='Failed' group by user_id,grp having count(*) >=3 ;
