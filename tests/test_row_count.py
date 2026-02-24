from utils.queries import get_row_count_query

def test_row_count(db_connection):
    cursor = db_connection.cursor()

    source_table = "SOURCE_EMPLOYEE"
    target_table = "TARGET_EMPLOYEE"

    cursor.execute(get_row_count_query(source_table))
    source_count = cursor.fetchone()[0]

    cursor.execute(get_row_count_query(target_table))
    target_count = cursor.fetchone()[0]

    assert source_count == target_count, \
        f"Row count mismatch! Source: {source_count}, Target: {target_count}"

    cursor.close()