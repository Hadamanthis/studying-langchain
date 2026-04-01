"""
    Familiarização com TypedDict e Pydantic.BaseModel
"""

from pydantic import BaseModel
from typing import TypedDict

class UserProfile(TypedDict):
    name: str
    age: int
    is_active: bool

class UserProfileModel(BaseModel):
    name: str
    age: int
    is_active: bool

user_typed_dict: UserProfile = {"name": "Dante", "age": 24, "is_active": True}
user_base_model: UserProfileModel = {"name": "Dante", "age": 24, "is_active": True}

print(user_typed_dict)
print(user_base_model)

user_base_model2 = UserProfileModel(name="Dante", age="25", is_active=True)
print(user_base_model2)
print(type(user_base_model2.age))