import oracledb

def get_connection():
    connection = oracledb.connect(
        user="system",
        password="klecet",
        dsn="localhost:1521/XEPDB1"
    )
    return connection