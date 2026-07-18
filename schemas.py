from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CalendarSlots(BaseModel):
    slot_start_dt: Any
    slot_end_dt: Any
    booked: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCalendarSlots(BaseModel):
    slot_start_dt: Any
    slot_end_dt: Any
    booked: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CmsBlogPosts(BaseModel):
    title: str
    slug: str
    content_rich_text: Optional[str]=None
    cover_image_url: Optional[str]=None
    tags: Optional[str]=None
    meta_description: Optional[str]=None
    published_at_dt: Optional[Any]=None
    author: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCmsBlogPosts(BaseModel):
    title: str
    slug: str
    content_rich_text: Optional[str]=None
    cover_image_url: Optional[str]=None
    tags: Optional[str]=None
    meta_description: Optional[str]=None
    published_at_dt: Optional[Any]=None
    author: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CmsGalleryImages(BaseModel):
    cloudinary_url: str
    category: str
    alt_text: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCmsGalleryImages(BaseModel):
    cloudinary_url: str
    category: str
    alt_text: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CmsTestimonials(BaseModel):
    client_name: str
    event_category: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    review_text: Optional[str]=None
    photo_url: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCmsTestimonials(BaseModel):
    client_name: str
    event_category: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    review_text: Optional[str]=None
    photo_url: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CrmLeads(BaseModel):
    full_name: str
    email: str
    phone: Optional[str]=None
    event_category: Optional[str]=None
    event_date_dt: Optional[Any]=None
    guest_count: Optional[Union[int, float]]=None
    budget_range: Optional[str]=None
    message: Optional[str]=None
    package_interest: Optional[str]=None
    status: Optional[str]=None
    source: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCrmLeads(BaseModel):
    full_name: str
    email: str
    phone: Optional[str]=None
    event_category: Optional[str]=None
    event_date_dt: Optional[Any]=None
    guest_count: Optional[Union[int, float]]=None
    budget_range: Optional[str]=None
    message: Optional[str]=None
    package_interest: Optional[str]=None
    status: Optional[str]=None
    source: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EventBookings(BaseModel):
    client_id: Optional[Union[int, float]]=None
    package_id: Optional[Union[int, float]]=None
    event_date_dt: Any
    event_category: Optional[str]=None
    venue: Optional[str]=None
    consultation_slot_dt: Optional[Any]=None
    payment_status: Optional[str]=None
    timeline_milestones: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadEventBookings(BaseModel):
    client_id: Optional[Union[int, float]]=None
    package_id: Optional[Union[int, float]]=None
    event_date_dt: Any
    event_category: Optional[str]=None
    venue: Optional[str]=None
    consultation_slot_dt: Optional[Any]=None
    payment_status: Optional[str]=None
    timeline_milestones: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ServicePackages(BaseModel):
    name: str
    price: float
    description: Optional[str]=None
    features: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadServicePackages(BaseModel):
    name: str
    price: float
    description: Optional[str]=None
    features: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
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




class PostCmsTestimonials(BaseModel):
    client_name: str = Field(..., max_length=100)
    event_category: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    review_text: Optional[str]=None
    photo_url: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCmsTestimonialsId(BaseModel):
    id: str = Field(..., max_length=100)
    client_name: str = Field(..., max_length=100)
    event_category: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    review_text: Optional[str]=None
    photo_url: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCmsBlogPosts(BaseModel):
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    content_rich_text: Optional[str]=None
    cover_image_url: Optional[str]=None
    tags: Optional[str]=None
    meta_description: Optional[str]=None
    published_at_dt: Optional[str]=None
    author: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCmsBlogPostsId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    content_rich_text: Optional[str]=None
    cover_image_url: Optional[str]=None
    tags: Optional[str]=None
    meta_description: Optional[str]=None
    published_at_dt: Optional[str]=None
    author: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCmsGalleryImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    cloudinary_url: str = Field(..., max_length=500)
    category: str = Field(..., max_length=50)
    alt_text: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEventBookings(BaseModel):
    client_id: Optional[Union[int, float]]=None
    package_id: Optional[Union[int, float]]=None
    event_date_dt: str = Field(..., max_length=100)
    event_category: Optional[str]=None
    venue: Optional[str]=None
    consultation_slot_dt: Optional[str]=None
    payment_status: Optional[str]=None
    timeline_milestones: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventBookingsId(BaseModel):
    id: str = Field(..., max_length=100)
    client_id: Optional[Union[int, float]]=None
    package_id: Optional[Union[int, float]]=None
    event_date_dt: str = Field(..., max_length=100)
    event_category: Optional[str]=None
    venue: Optional[str]=None
    consultation_slot_dt: Optional[str]=None
    payment_status: Optional[str]=None
    timeline_milestones: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCmsGalleryImages(BaseModel):
    cloudinary_url: str = Field(..., max_length=500)
    category: str = Field(..., max_length=50)
    alt_text: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCalendarSlots(BaseModel):
    slot_start_dt: str = Field(..., max_length=100)
    slot_end_dt: str = Field(..., max_length=100)
    booked: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCalendarSlotsId(BaseModel):
    id: str = Field(..., max_length=100)
    slot_start_dt: str = Field(..., max_length=100)
    slot_end_dt: str = Field(..., max_length=100)
    booked: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostServicePackages(BaseModel):
    name: str = Field(..., max_length=50)
    price: Any = Field(...)
    description: Optional[str]=None
    features: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicePackagesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    price: Any = Field(...)
    description: Optional[str]=None
    features: Optional[str]=None
    featured: Optional[Union[int, float]]=None
    active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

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



class PostCrmLeads(BaseModel):
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    phone: Optional[str]=None
    event_category: Optional[str]=None
    event_date_dt: Optional[str]=None
    guest_count: Optional[Union[int, float]]=None
    budget_range: Optional[str]=None
    message: Optional[str]=None
    package_interest: Optional[str]=None
    status: Optional[str]=None
    source: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCrmLeadsId(BaseModel):
    id: str = Field(..., max_length=100)
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    phone: Optional[str]=None
    event_category: Optional[str]=None
    event_date_dt: Optional[str]=None
    guest_count: Optional[Union[int, float]]=None
    budget_range: Optional[str]=None
    message: Optional[str]=None
    package_interest: Optional[str]=None
    status: Optional[str]=None
    source: Optional[str]=None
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

class GetCmsTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for get_cms_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCmsTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cms_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCmsBlogPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_cms_blog_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_event_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCalendarSlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_calendar_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCmsGalleryImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_cms_gallery_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_event_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCalendarSlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_calendar_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCmsBlogPostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cms_blog_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCmsGalleryImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_cms_gallery_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetServicePackagesIdQueryParams(BaseModel):
    """Query parameter validation for get_service_packages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteServicePackagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_service_packages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCrmLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_crm_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCrmLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_crm_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
