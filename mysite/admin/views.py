from mysite.database.models import  (
    UserProfile, Review, Region, Property, District, City, RefreshToken
)
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.first_name, UserProfile.last_name, UserProfile.age, UserProfile.role]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id]


class RegionAdmin(ModelView, model=Region):
    column_list = [
        Region.id, Region.region_name]


class PropertyAdmin(ModelView, model=Property):
    column_list = [
        Property.id, Property.description, Property.address,
        Property.condition, Property.images, Property.documents, Property.rooms, Property.floor, Property.price
    ]


class DistrictAdmin(ModelView, model=District):
    column_list = [
        District.id, District.district_name]


class CityAdmin(ModelView, model=City):
    column_list = [
        City.id, City.city_name]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id]
