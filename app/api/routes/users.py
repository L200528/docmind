from fastapi import APIRouter
from app.schemas.users import UserCreate
from app.models.users import Users
from sqlalchemy.orm import Session
from fastapi import Depends
from app.core.database import get_db
from passlib.context import CryptContext 
pwd_context =  CryptContext(schemes=["bcrypt"],deprecated="auto")

router = APIRouter()
@router.post("/")
def register_users(user: UserCreate,db: Session = Depends(get_db)):
    hashed_pwd = pwd_context.hash(user.password)
    db_user = Users(username=user.username,hashed_password=hashed_pwd)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return  {"message":"用户注册成功！","username":user.username }