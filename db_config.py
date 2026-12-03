import mysql.connector

# Database connection details
def get_database_connection():

     connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "2bQsx7r5Svpind4.root",
        password = "8EPwKSuQET9dkTxT",
        database = "student_task_manager",
        port = 4000
     )

     return connection