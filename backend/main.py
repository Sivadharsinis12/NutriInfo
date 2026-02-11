from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse
import json
import uvicorn
import os

app = FastAPI()

# Get absolute paths
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../frontend"))
data_file = os.path.join(os.path.dirname(__file__), 'food_data.json')

# This part is CRITICAL. It allows your HTML to talk to Python.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/frontend", StaticFiles(directory=frontend_dir), name="frontend")

@app.get("/")
def landing():
    return RedirectResponse("/frontend/index.html")

@app.get("/favicon.ico")
def favicon():
    return {}

@app.get("/api/status")
def root():
    return {"message": "NutriInfo API is running 🚀"}

@app.get("/food/{name}")
async def get_nutrition(name: str):
    with open(data_file, 'r') as f:
        data = json.load(f)

    food_item = name.lower()
    for item in data:
        if item['name'].lower() == food_item:
            return item
    raise HTTPException(status_code=404, detail="Food not found")

@app.get("/food_data.json")
async def get_food_data():
    with open(data_file, 'r') as f:
        data = json.load(f)
    # Convert array to object format expected by frontend
    food_dict = {}
    for item in data:
        food_dict[item['name'].lower()] = item
    return food_dict

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
