from airflow.sdk import dag, task, Context
from typing import Dict, Any


@dag
def xcom_dag():
  
  @task
  def t1() -> Dict[str, Any]:
  # def t1() -> int:
  # def t1(context: Context):
    # context['ti'].xcom_push(key='my_key', value=val)
    val = 42
    my_sent = 'Hello World'
    return {
      'val': val,
      'sent': my_sent,
    }

  @task
  def t2(data: Dict[str, Any]):
  # def t2(val: int):
  # def t2(context: Context):
    # val = context['ti'].xcom_pull(task_id='t1', key='my_key')
    print('>>> my_val', data['val'])
    print('>>> my_sent', data['sent'])


  t2(t1())
  # t1() >> t2()

xcom_dag()
