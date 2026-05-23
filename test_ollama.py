from app.services.llm_service import generate_sql

result = generate_sql("show all customers")

print(result)