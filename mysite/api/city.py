from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import City
from mysite.database.schema import CityInputSchema, CityOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

city_router = APIRouter(prefix='/city',tags=['City'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@city_router.post('/',response_model=CityOutSchema)
async def create_review(review:CityInputSchema,db: Session = Depends(get_db)):
    review_db = City(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@city_router.get('/',response_model=List[CityOutSchema])
async def list_review(db: Session = Depends(get_db)):
     return db.query(City).all()

@city_router.get('/{city.id}/',response_model=CityOutSchema)
async def detail_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(City).filter(City.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей',status_code=400)

    return review_db


@city_router.put('/{city.id}/',response_model=dict)
async def update_review(review_id: int, review: CityInputSchema ,
                          db: Session = Depends(get_db)):
    review_db =  db.query(City).filter(City.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    for review_key,review_value in review.dict().items():
        setattr(review_db,review_key,review_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Категори озгорулду'}


@city_router.delete('/{city.id}/',response_model=dict)
async def delete_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(City).filter(City.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'massage': 'категории удален'}
