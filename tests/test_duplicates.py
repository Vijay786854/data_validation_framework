from utils.queries import get_duplicate_query

def test_duplicates(db_connection):
    cursor = db_connection.cursor()

    table_name = "TARGET_EMPLOYEE"
    column_name = "EMP_ID"

    cursor.execute(get_duplicate_query(table_name, column_name))
    duplicate_count = cursor.fetchone()[0]

    assert duplicate_count == 0, \
        f"Duplicate values found: {duplicate_count}"

    cursor.close()