from fastapi import fastAPI
from app.api import admin ,auth
app=FastAPI(title="ADV RAG" ,version="0.1.0-lesson-0")
app.inculde_