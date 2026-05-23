from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
import os
import shutil

from app.services.llm_service import generate_sql
from app.services.sql_service import (
    get_schema,
    execute_query,
    save_query_history,
    get_history,
    delete_history_item,
    clear_history,
)

from app.services.stt_service import transcribe_audio

router = APIRouter()


# ==========================================
# REQUEST MODEL
# ==========================================
class QueryRequest(BaseModel):
    query: str


# ==========================================
# TEXT QUERY
# ==========================================
@router.post("/query/text")
async def text_query(request: QueryRequest):

    try:

        query = request.query

        print("\n========================")
        print("TEXT QUERY")
        print("========================")
        print(query)

        # GET SCHEMA
        schema = get_schema()

        # GENERATE SQL
        sql_query = generate_sql(query, schema)

        print("\n========================")
        print("GENERATED SQL")
        print("========================")
        print(sql_query)

        # EXECUTE QUERY
        result = execute_query(sql_query)

        # SAVE HISTORY
        save_query_history(query, sql_query)

        return {
            "status": "success",
            "transcript": query,
            "sql": sql_query,
            "result": result.get("data", []),
            "message": f"Found {len(result.get('data', []))} records."
        }

    except Exception as e:

        print("\nTEXT QUERY ERROR")
        print(str(e))

        return {
            "status": "error",
            "message": str(e),
            "transcript": "",
            "sql": "",
            "result": []
        }


# ==========================================
# AUDIO QUERY
# ==========================================
@router.post("/query/audio")
async def audio_query(file: UploadFile = File(...)):

    try:

        os.makedirs("temp", exist_ok=True)

        audio_path = f"temp/{file.filename}"

        with open(audio_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print("\n========================")
        print("AUDIO FILE SAVED")
        print("========================")
        print(audio_path)

        # TRANSCRIBE AUDIO
        transcript = transcribe_audio(audio_path)

        print("\n========================")
        print("TRANSCRIPT")
        print("========================")
        print(transcript)

        # GET SCHEMA
        schema = get_schema()

        # GENERATE SQL
        sql_query = generate_sql(transcript, schema)

        print("\n========================")
        print("GENERATED SQL")
        print("========================")
        print(sql_query)

        # EXECUTE SQL
        result = execute_query(sql_query)

        # SAVE HISTORY
        save_query_history(transcript, sql_query)

        return {
            "status": "success",
            "transcript": transcript,
            "sql": sql_query,
            "result": result.get("data", []),
            "message": f"Found {len(result.get('data', []))} records."
        }

    except Exception as e:

        print("\nAUDIO QUERY ERROR")
        print(str(e))

        return {
            "status": "error",
            "message": str(e),
            "transcript": "",
            "sql": "",
            "result": []
        }


# ==========================================
# GET HISTORY
# ==========================================
@router.get("/history")
async def history():

    try:

        history_data = get_history()

        return {
            "status": "success",
            "history": history_data
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }


# ==========================================
# DELETE SINGLE HISTORY
# ==========================================
@router.delete("/history/{history_id}")
async def delete_history(history_id: int):

    try:

        delete_history_item(history_id)

        return {
            "status": "success",
            "message": "History deleted"
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }


# ==========================================
# CLEAR ALL HISTORY
# ==========================================
@router.delete("/history")
async def clear_all_history_route():

    try:

        clear_history()

        return {
            "status": "success",
            "message": "All history cleared"
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }