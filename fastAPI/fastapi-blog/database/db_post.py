from database.models import DbPost
from routers.schemas import PostBase
from sqlalchemy.orm import Session
import datetime

def create_post(db: Session, post: PostBase):
    new_post=DbPost(
        image_url=post.image_url,
        title=post.title,
        content=post.content,
        creator=post.creator,
        timeStamp=datetime.datetime.now()
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)        
    return new_post


def get_all_posts(db: Session):
    posts = db.query(DbPost).all()
    return posts

def delete(id:int, db: Session):
    post = db.query(DbPost).filter(DbPost.id == id).first()
    if post:
        db.delete(post)
        db.commit()
        return {"message": "Post deleted successfully"}
    else:
        return {"message": "Post not found"}