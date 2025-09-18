from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
# Initialize FastAPI app
app = FastAPI()
# Setup Jinja2Templates (no JinjaX here)
templates = Jinja2Templates(directory="templates")
# Mount static files
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
# Sample product data
products = [
   {
       "id": 1,
       "name": "Laptop",
       "description": "A powerful and lightweight laptop for professionals.",
       "price": 1200.00,
       "image": "https://via.placeholder.com/300x200.png?text=Laptop",
   },
   {
       "id": 2,
       "name": "Smartphone",
       "description": "The latest model with a high-resolution camera and long battery life.",
       "price": 800.00,
       "image": "https://via.placeholder.com/300x200.png?text=Smartphone",
   },
   {
       "id": 3,
       "name": "Headphones",
       "description": "Noise-cancelling over-ear headphones for an immersive experience.",
       "price": 150.00,
       "image": "https://via.placeholder.com/300x200.png?text=Headphones",
   },
]
@app.get("/")
async def index(request: Request):
   return templates.TemplateResponse(
       "index.html",
       {"request": request, "products": products}
   )
if __name__ == "__main__":
   import uvicorn
   uvicorn.run(app, host="127.0.0.1", port=8000)