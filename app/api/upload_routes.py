from fastapi import APIRouter, UploadFile, File
import pandas as pd
import sqlite3
import os

router = APIRouter()

DATABASE_PATH = "data/voice_ai.db"


@router.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):

    try:

        # CREATE DATA FOLDER
        os.makedirs("data", exist_ok=True)

        # READ CSV
        df = pd.read_csv(file.file)

        print("\n======================")
        print("CSV PREVIEW")
        print("======================")
        print(df.head())

        # CONNECT DATABASE
        conn = sqlite3.connect(DATABASE_PATH)

        # SAVE TO employees TABLE
        df.to_sql(
            "employees",
            conn,
            if_exists="replace",
            index=False
        )

        conn.commit()

        # VERIFY INSERT
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM employees")

        count = cursor.fetchone()[0]

        conn.close()

        print("\n======================")
        print("ROWS INSERTED")
        print("======================")
        print(count)

        return {
            "success": True,
            "message": f"{count} rows uploaded successfully"
        }

    except Exception as e:

        print("\nUPLOAD ERROR")
        print(str(e))

        return {
            "success": False,
            "error": str(e)
        }