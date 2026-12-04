import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "rSu7PgfavVxgR1C.root",
        password = "BGATUAXF7NTecl6p",
        database = "student_task_manager",
        port=4000
        
    )

    return connection