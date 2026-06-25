from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Customers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    dth_number: str
    mobile_number: str
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCustomers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    dth_number: str
    mobile_number: str
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    message: str
    is_read: Optional[Union[int, float]]=None
    triggered_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    message: str
    is_read: Optional[Union[int, float]]=None
    triggered_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recharges(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    recharge_date_dt: Any
    next_due_date_dt: Any
    bill_image_path: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecharges(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    recharge_date_dt: Any
    next_due_date_dt: Any
    bill_image_path: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    user_id: Optional[int]=None
    name: str = Field(..., max_length=100)
    dth_number: str = Field(..., max_length=50)
    mobile_number: str = Field(..., max_length=15)
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    name: str = Field(..., max_length=100)
    dth_number: str = Field(..., max_length=50)
    mobile_number: str = Field(..., max_length=15)
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecharges(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    recharge_date_dt: str = Field(..., max_length=100)
    next_due_date_dt: str = Field(..., max_length=100)
    bill_image_path: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRechargesId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_id: Optional[Union[int, float]]=None
    recharge_date_dt: str = Field(..., max_length=100)
    next_due_date_dt: str = Field(..., max_length=100)
    bill_image_path: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    message: str = Field(..., max_length=100)
    is_read: Optional[Union[int, float]]=None
    triggered_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_id: Optional[Union[int, float]]=None
    message: str = Field(..., max_length=100)
    is_read: Optional[Union[int, float]]=None
    triggered_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRechargesIdQueryParams(BaseModel):
    """Query parameter validation for get_recharges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRechargesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recharges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
