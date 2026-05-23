def format_response(data):
    if not data:
        return "No results found."

    return f"Found {len(data)} records."