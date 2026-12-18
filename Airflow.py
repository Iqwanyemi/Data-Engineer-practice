1. on_failure_callback   # Runs when task fails
on_success_callback   # Runs when task succeeds

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def my_task():
    print("Task executed")

def success_alert(context):
    print(f"Task {context['task_instance'].task_id} succeeded!")

def failure_alert(context):
    print(f"Task {context['task_instance'].task_id} failed!")

task = PythonOperator(
    task_id="sample_task",
    python_callable=my_task,
    on_success_callback=success_alert,
    on_failure_callback=failure_alert
)
=========================================================================
2. depends_on_past:if true,a task cant run unless the previous schedule succeeded
========================================================================
  3. sample dag with dependencies:
    from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def task_a():
    print("Task a is done")

def task_b():
    print("Task b is done")

def task_c():
    print("Task c is done")

with DAG(
    dag_id="sample_dag",
    start_date=datetime(2026, 1, 1),
    schedule="@daily"
) as dag:

    a = PythonOperator(
        task_id="task_a",
        python_callable=task_a
    )

    b = PythonOperator(
        task_id="task_b",
        python_callable=task_b
    )

    c = PythonOperator(
        task_id="task_c",
        python_callable=task_c
    )

    [a, b] >> c

=====================================
4.Create an Airflow DAG named weekday_half_hour_dag that 
runs every 30 minutes on weekdays (Monday-Friday), executes the run_the_data_pipeline task which calls run_job(), retries failed executions up to 3 times, and waits 5 minutes between retries.

  from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

def run_job():
    print("run the pipeline")

default_args = {
    "retries": 3,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="weekday_half_hour_dag",
    start_date=datetime(2026, 1, 1),
    schedule="*/30 * * * 1-5",
    catchup=False,
    default_args=default_args
) as dag:

    task = PythonOperator(
        task_id="run_the_data_pipeline",
        python_callable=run_job
    )
  ===============================================
5.Interview Answer: How to Run DAG2 After DAG1 in Airflow?
We can use TriggerDagRunOperator to trigger DAG2 after DAG1 completes successfully.
    Interview Answer: "In Cloud Composer, I use TriggerDagRunOperator to trigger
    the second DAG after the first DAG's tasks complete successfully. Alternatively, I can use ExternalTaskSensor when DAG2 needs to wait for DAG1."
=========
6.What is the purpose of Time Sensors in Airflow?
A TimeSensor makes a task wait until a specific time before continuing.

Key points:
1. Waits until a specified time.
2. Prevents downstream tasks from running too early.
3. Useful when source data is expected at a particular time.
4. mode="reschedule" frees the worker slot between checks.
5. The configured DAG timezone matters.
Interview answer:

"We use TimeSensor when a task must wait until a particular time. For example, if a source system is expected to finish loading data by 10 AM, we can delay processing until then."

Note: A TimeSensor checks the time, not whether the source data has actually arrived.
    
===============================================
7.Sensors in Airflow are special operators that wait until a specific condition is satisfied before triggering downstream tasks.

## **1. TimeSensor**

- Waits until a specified time is reached.
- Once the time is reached, the downstream task starts.
- Example: Start data processing only after 10 AM.

```
from airflow.sensors.time_sensor import TimeSensorfrom datetime import timewait_time = TimeSensor(    task_id="wait_for_time",    target_time=time(10, 0),    mode="reschedule")
```

## **2. GCSObjectExistenceSensor**

- Checks whether a specific file exists in a GCS bucket.
- If the file is not available, it keeps checking at regular intervals.
- Once the file arrives, the downstream task starts.

```
from airflow.providers.google.cloud.sensors \    .gcs import GCSObjectExistenceSensorwait_file = GCSObjectExistenceSensor(    task_id="wait_for_file",    bucket="raw-bucket",    object="input/sales.csv",    poke_interval=60,    timeout=3600,    mode="reschedule")
```

- `poke_interval=60`: Checks every 60 seconds.
- `timeout=3600`: Fails if the condition is not satisfied within one hour.

## **3. ExternalTaskSensor**

- Waits for another DAG or a specific task in another DAG to complete.
- Used to maintain dependencies between multiple DAGs.
- Example: Start the transformation DAG only after the ingestion DAG succeeds.

```
from airflow.sensors.external_task \    import ExternalTaskSensorwait_dag = ExternalTaskSensor(    task_id="wait_for_ingestion",    external_dag_id="ingestion_dag",    external_task_id="load_data",    allowed_states=["success"],    mode="reschedule")
```

By default, it checks the external task for the corresponding logical date.

## **Quick revision**

| Sensor                   | Waits for                      |
| ------------------------ | ------------------------------ |
| TimeSensor               | Specific time                  |
| GCSObjectExistenceSensor | File arrival in GCS            |
| ExternalTaskSensor       | Another DAG or task completion |

### **Sensor modes**

- **poke:** Occupies a worker slot while waiting.
- **reschedule:** Releases the worker slot between checks, improving resource utilization.

For long waiting periods, I prefer `reschedule` mode or deferrable sensors where supported.
===========================================
6. What is the use of sensors?
- Sensors are special operators that wait for a particular condition to be satisfied.
- For example, waiting for a file to arrive in GCS before triggering a pipeline.
- Once the condition is satisfied, the downstream task starts.
Examples: GCSObjectExistenceSensor, ExternalTaskSensor, TimeSensor.
=============================================
8.`catchup=True` in Airflow automatically creates DAG runs for all missed scheduled intervals from the `start_date`, provided those intervals have completed.

### **Example**

```
with DAG(    dag_id="daily_pipeline",    start_date=datetime(2026, 12, 1),    schedule="@daily",    catchup=True) as dag:
```

Suppose we enable the DAG on December 5.

| Data interval date | catchup=True | catchup=False |
| ------------------ | ------------ | ------------- |
| Dec 1              | Runs         | Skipped       |
| Dec 2              | Runs         | Skipped       |
| Dec 3              | Runs         | Skipped       |
| Dec 4              | Runs         | Runs          |

### **Difference**

- **catchup=True:** Processes all missed scheduled intervals.
- **catchup=False:** Processes only the latest completed scheduled interval and continues with future schedules.

### **When do we use it?**

- **True:** When historical data processing is mandatory, such as daily financial transactions.
- **False:** When we only need the latest data, such as refreshing a current dashboard.

**Important:** Catchup creates historical DAG runs, but your ETL code must use the DAG's data interval to process the corresponding historical data correctly.
===============================================================
    9. if task 2,3 fails need to call task 5 if success task4
    
    from airflow.utils.trigger_rule import TriggerRule

task_4 = PythonOperator(
    task_id="task_4",
    python_callable=success_function,
    trigger_rule=TriggerRule.ALL_SUCCESS
)

task_5 = PythonOperator(
    task_id="task_5",
    python_callable=failure_function,
    trigger_rule=TriggerRule.ALL_FAILED
)

# Task dependencies
task_1 >> [task_2, task_3]

[task_2, task_3] >> task_4

[task_2, task_3] >> task_5

Common trigger rules
Trigger rule	Meaning
ALL_SUCCESS	All upstream tasks succeed
ALL_FAILED	All upstream tasks fail or are upstream_failed
ONE_FAILED	At least one upstream task fails or is upstream_failed
ONE_SUCCESS	At least one upstream task succeeds
ALL_DONE	All upstream tasks finish, regardless of status
====================
    1. What is a Hook in Airflow?
A Hook is used to connect Airflow with an external system or service.

For example, in your GCP data pipeline, Airflow needs to communicate with:
- Google Cloud Storage (GCS)
- Dataproc
- BigQuery
Hooks help establish these connections and execute operations.
Common GCP hooks
Hook	Purpose
GCSHook	Read/write files in GCS
BigQueryHook	Execute BigQuery queries
DataprocHook	Interact with Dataproc
GoogleBaseHook	Base class for Google Cloud connections
Example: GCS Hook
    
from airflow.providers.google.cloud.hooks.gcs import GCSHook
    def check_gcs_file():    
    hook = GCSHook(        gcp_conn_id="google_cloud_default"    )    
exists = hook.exists(        bucket_name="customer-raw",        object_name="customer.csv"    )   
print(exists)


Operator vs Hook vs Sensor
Component	Purpose
Operator	Defines a task
Hook	Connects to an external system
Sensor	Waits for a condition
Example:
- DataprocSubmitJobOperator submits a PySpark job.
- GCSHook checks or accesses GCS files.
- GCSObjectExistenceSensor waits for a file to arrive in GCS.
