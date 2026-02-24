def get_row_count_query(table_name):
    return f"SELECT COUNT(*) FROM {table_name}"

def get_null_count_query(table_name, column_name):
    return f"""
    SELECT COUNT(*) 
    FROM {table_name}
    WHERE {column_name} IS NULL
    """

def get_duplicate_query(table_name, column_name):
    return f"""
    SELECT COUNT(*) 
    FROM (
        SELECT {column_name}, COUNT(*) 
        FROM {table_name}
        GROUP BY {column_name}
        HAVING COUNT(*) > 1
    )
    """