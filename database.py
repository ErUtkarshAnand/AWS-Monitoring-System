import pymysql

connection = pymysql.connect(
    host='localhost',
    user='root',
    password='tiger',
    database='aws_monitor'
)

def save_log(cpu):

    cursor = connection.cursor()

    sql = """
    insert into cpu_logs(cpu_usage)
    values(%s)
    """

    cursor.execute(sql, (cpu,))
    connection.commit()

    print("Log saved successfully")