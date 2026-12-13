from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.document import Document
from app.schemas.documents import DocumentCreate

router = APIRouter()

@router.get("/")
def get_documents(db: Session = Depends(get_db)):
    return db.query(Document).all()

@router.post("/")
def create_document(document:DocumentCreate, db: Session = Depends(get_db)):
    db_document = Document(title=document.title,content=document.content)
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return db_document
    