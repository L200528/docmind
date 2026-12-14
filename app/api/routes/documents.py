from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.document import Document
from app.schemas.documents import DocumentCreate
from fastapi import HTTPException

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

@router.get("/{document_id}")
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()
    if document is None:
        raise HTTPException (status_code= 404,detail="文档不存在")
    else:
        return document

@router.put("/{document_id}")
def update_document(document_id: int, document: DocumentCreate, db: Session = Depends(get_db)):
    db_document = db.query(Document).filter(Document.id == document_id).first()
    if db_document is None:
        raise HTTPException (status_code= 404,detail="文档不存在")
    else:
        db_document.title = document.title
        db_document.content = document.content
        db.commit()
        db.refresh(db_document)
        return db_document

@router.delete("/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    db_document = db.query(Document).filter(Document.id == document_id).first()
    if db_document is None:
        raise HTTPException(status_code= 404,detail="文档不存在")
    db.delete(db_document)
    db.commit()
    return {"message": "文档已删除"}