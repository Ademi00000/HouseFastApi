from fastapi import FastAPI
from sqladmin import Admin

from house_app.database.db import engine
from house_app.admin.views import (
    UserProfileAdmin,
    RefreshTokenAdmin,
    RegionAdmin,
    CityAdmin,
    DistrictAdmin,
    PropertyAdmin,
    PropertyImageAdmin,
    ReviewAdmin,
)

def setup_admin(app: FastAPI):
    admin = Admin(app, engine)

    admin.add_view(UserProfileAdmin)
    admin.add_view(RefreshTokenAdmin)
    admin.add_view(RegionAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(DistrictAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(PropertyImageAdmin)
    admin.add_view(ReviewAdmin)
