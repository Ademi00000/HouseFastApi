from sqladmin import ModelView
from house_app.database.models import RefreshToken
from house_app.database.models import (
    UserProfile,
    Region,
    City,
    District,
    Property,
    PropertyImage,
    Review,
)


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [
        UserProfile.id,
        UserProfile.username,
        UserProfile.email,
        UserProfile.role,
    ]


class RegionAdmin(ModelView, model=Region):
    column_list = [Region.id, Region.region_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name, City.region_id]


class DistrictAdmin(ModelView, model=District):
    column_list = [District.id, District.district_name, District.city_id]


class PropertyAdmin(ModelView, model=Property):
    column_list = [
        Property.id,
        Property.title,
        Property.price,
        Property.city_id,
    ]


class PropertyImageAdmin(ModelView, model=PropertyImage):
        column_list = [
            PropertyImage.id,
            PropertyImage.property_image,  # <-- УШУ ТУУРА
            PropertyImage.property_id,
        ]

class ReviewAdmin(ModelView, model=Review):
        column_list = [
            Review.id,
            Review.author,
            Review.seller,
            Review.rating,
            Review.comment,
        ]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [
        RefreshToken.id,
        RefreshToken.user_id,
        RefreshToken.token,
        RefreshToken.created_date,
    ]



