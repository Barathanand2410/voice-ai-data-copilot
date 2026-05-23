def generate_summary(data):

    count = len(data)

    if count == 0:
        return "No records found."

    return f"Found {count} matching records."