from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Region
from mysite.database.schema import RegionOutSchema,RegionInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

region_router = APIRouter(prefix='/region',tags=['Region'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@region_router.post('/',response_model=RegionOutSchema)
async def create_review(review:RegionInputSchema,db: Session = Depends(get_db)):
    review_db = Region(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@region_router.get('/',response_model=List[RegionOutSchema])
async def list_review(db: Session = Depends(get_db)):
     return db.query(Region).all()

@region_router.get('/{region.id}/',response_model=RegionOutSchema)
async def detail_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(Region).filter(Region.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей',status_code=400)

    return review_db


@region_router.put('/{region.id}/',response_model=dict)
async def update_review(review_id: int, review: RegionInputSchema ,
                          db: Session = Depends(get_db)):
    review_db =  db.query(Region).filter(Region.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    for review_key,review_value in review.dict().items():
        setattr(review_db,review_key,review_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Категори озгорулду'}


@region_router.delete('/{region.id}/',response_model=dict)
async def delete_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(Region).filter(Region.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'massage': 'категории удален'}
