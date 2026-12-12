from fastapi import APIRouter
from app.schemas.documents import DocumentCreate

router = APIRouter()

@router.get("/")
def get_documents():
    return []

@router.post("/")
def create_document(document:DocumentCreate):
    return {"message":"文档接收成功","data":document}