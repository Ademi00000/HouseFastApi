from fastapi import FastAPI
from house_app.api import users, auth, region, city, district, property, PropertyImage, review
import uvicorn
from house_app.admin.setup import setup_admin



house_app = FastAPI(title="House Project")

house_app.include_router(users.user_router)
house_app.include_router(auth.auth_router)
house_app.include_router(region.region_router)
house_app.include_router(city.city_router)
house_app.include_router(district.district_router)
house_app.include_router(property.property_router)
house_app.include_router(PropertyImage.property_image_router)
house_app.include_router(review.review_router)


setup_admin(house_app)

if __name__ == '__main__':
    uvicorn.run(house_app, host='127.0.0.1', port=8001)
