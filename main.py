from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from database import get_connection
from pydantic import BaseModel

app = FastAPI()


class Seromon(BaseModel):
    title: str
    author: str
    series: str
    tags: str
    date: str
    duration: str
    thumbnail_url: str 
    audio_url: str
    top_played: bool


@app.get("/sermons")
def get_users():
    conn = get_connection()
    cur = conn.cursor()
    dbname="audiolib"

    cur.execute("SELECT * FROM sermons;")
    rows = cur.fetchall()

    sermons = []
    for row in rows:
        sermons.append({
            "id": row[0],
            "title": row[1],
            "author": row[2],
            "series": row[3],
            "tags": row[4],
            "date": row[5],
            "duration": row[6],
            "thumbnail_url": row[7],
            "audio_url": row[8],
            "top_played": row[9],
            "created_at": row[10]
        })

    cur.close()
    conn.close()

    return JSONResponse(content=jsonable_encoder(sermons))



@app.post("/sermon")
def add_sermon(sermon: Seromon):
    sermon_data = sermon.dict()
    conn = get_connection()
    cur = conn.cursor()
    dbname="audiolib"

    sql = """
        INSERT INTO sermons
        (title, author, series, tags, date, duration, thumbnail_url, audio_url, top_played)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);
        """

    data = (
        sermon_data["title"], 
        sermon_data["author"], 
        sermon_data["series"],
        sermon_data["tags"], 
        sermon_data["date"], 
        sermon_data["duration"], 
        sermon_data["thumbnail_url"], 
        sermon_data["audio_url"], 
        sermon_data["top_played"],)
    
    cur.execute(sql, data)

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "Sermon added successfully"} 


@app.get("/sermon/{id}")
def get_sermon(id: int):
    conn = get_connection()
    cur = conn.cursor()
    dbname="audiolib"


    cur.execute("SELECT * FROM sermons WHERE id = %s;", (id,))
    row = cur.fetchone()

    if row is None:
        return {"error": "Sermon not found"}
    
    sermon = {
    "id": row[0],
    "title": row[1],
    "author": row[2],
    "series": row[3],
    "tags": row[4],
    "date": row[5],
    "duration": row[6],
    "thumbnail_url": row[7],
    "audio_url": row[8],
    "top_played": row[9],
    "created_at": row[10]
    }

    return JSONResponse(content=jsonable_encoder(sermon))



# Update a task
@app.put("/sermons/{id}")
def update_task(id: int, updated_sermon: Seromon):
    updated_sermon_data = updated_sermon.dict()
    conn = get_connection()
    cur = conn.cursor()


    cur.execute("SELECT * FROM sermons WHERE id = %s;", (id,))
    row = cur.fetchone()

    if row is None:
        return {"error": "Sermon not found"}
    
    sql = """
        UPDATE sermons
        SET title = %s, author = %s, series = %s, tags = %s, date = %s, duration = %s, thumbnail_url = %s, audio_url = %s, top_played = %s
        WHERE id = %s;
        """

    data = (
        updated_sermon_data["title"], 
        updated_sermon_data["author"], 
        updated_sermon_data["series"],
        updated_sermon_data["tags"], 
        updated_sermon_data["date"], 
        updated_sermon_data["duration"], 
        updated_sermon_data["thumbnail_url"], 
        updated_sermon_data["audio_url"], 
        updated_sermon_data["top_played"],
        id
        )
    
    cur.execute(sql, data)

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "Sermon updated successfully"}


@app.delete("/sermons/{id}")
def delete_task(id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM sermons WHERE id = %s;", (id,))
    row = cur.fetchone()

    if row is None:
        return {"error": "Sermon not found"}
    
    cur.execute("DELETE FROM sermons WHERE id = %s", (id,))

    conn.commit()
    cur.close()
    conn.close()

    return {"message": f"Sermon with ID {id} has been deleted successfully"}
