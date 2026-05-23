conversation_memory = []


# =========================
# SAVE MEMORY
# =========================
def save_to_memory(user_query, sql_query):

    global conversation_memory

    conversation_memory.append({

        "query": user_query,

        "sql": sql_query

    })

    # Keep only last 5
    conversation_memory = conversation_memory[-5:]


# =========================
# GET MEMORY
# =========================
def get_memory():

    return conversation_memory