from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Merchants(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    business_name: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMerchants(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    business_name: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    merchant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCustomers(BaseModel):
    merchant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    sent_at_dt: Optional[Any]=None


class ReadReminders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    sent_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTransactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMerchants(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    business_name: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMerchantsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    business_name: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    merchant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: Union[int, float] = Field(...)
    merchant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: Union[int, float] = Field(...)
    customer_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMerchantsIdQueryParams(BaseModel):
    """Query parameter validation for get_merchants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMerchantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_merchants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
