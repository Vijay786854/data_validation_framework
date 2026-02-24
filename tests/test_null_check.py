from utils.queries import get_null_count_query

def test_null_values(db_connection):
    cursor = db_connection.cursor()

    table_name = "TARGET_EMPLOYEE"
    column_name = "EMP_ID"

    cursor.execute(get_null_count_query(table_name, column_name))
    null_count = cursor.fetchone()[0]

    assert null_count == 0, \
        f"Null values found in {column_name}: {null_count}"

    cursor.close()