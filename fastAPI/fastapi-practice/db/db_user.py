from fastapi import HTTPException
from sqlalchemy.orm.session import Session
from db.hash import Hash
from db.models import DbUser
from schemas import UserBase
def create_user(db: Session,request:UserBase):
    new_user=DbUser(
        username=request.username,
        email=request.email,
        password=Hash.bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user 

def get_all_users(db:Session):
    return db.query(DbUser).all()

def get_user(id:int,db:Session):

    user= db.query(DbUser).filter(DbUser.id == id).first()
    if not user:
      raise HTTPException(status_code=404, detail=f'userid {id} not found')
    return     

def get_user_by_username(db:Session,username:str):
    user= db.query(DbUser).filter(DbUser.username == username).first()
    if not user:
      raise HTTPException(status_code=404, detail=f'username {username} not found')
    return user


def update_user(id:int,request:UserBase,db:Session):
    user= db.query(DbUser).filter(DbUser.id == id)
    if not user.first():
      raise HTTPException(status_code=404, detail=f'userid {id} not found')
    user.update({
        DbUser.username: request.username,
        DbUser.email: request.email,
        DbUser.password: Hash.bcrypt(request.password)
    })
    db.commit()
    return "OK"

def delete_user(id:int,db:Session):
    user=db.query(DbUser).filter(DbUser.id == id).first()
    db.delete(user)
    db.commit()
    return "User deleted successfully"