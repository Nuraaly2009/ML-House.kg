from fastapi import FastAPI
import uvicorn
from mysite.api import user, review, region, property, district, city, auth
from mysite.admin.setup import setup_admin
from mysite.api import predict_price

house_app = FastAPI(title='House_Project')
house_app.include_router(user.user_router)
house_app.include_router(review.review_router)
house_app.include_router(region.region_router)
house_app.include_router(property.property_router)
house_app.include_router(district.district_router)
house_app.include_router(city.city_router)
house_app.include_router(auth.auth_router)
setup_admin(house_app)
house_app.include_router(predict_price.predict_router)

if __name__ == '__main__':
    uvicorn.run(house_app, host='127.0.0.1', port=8001)
