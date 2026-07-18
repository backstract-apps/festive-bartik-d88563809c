from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class CalendarSlots(Base):
    __tablename__ = "calendar_slots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    slot_start_dt = Column(DateTime, server_default=text_sql("now()"))
    slot_end_dt = Column(DateTime, server_default=text_sql("now()"))
    booked = Column(Integer, nullable=True)
    booking_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CmsBlogPosts(Base):
    __tablename__ = "cms_blog_posts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    slug = Column(String)
    content_rich_text = Column(String, nullable=True)
    cover_image_url = Column(String, nullable=True)
    tags = Column(String, nullable=True)
    meta_description = Column(String, nullable=True)
    published_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    author = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CmsGalleryImages(Base):
    __tablename__ = "cms_gallery_images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cloudinary_url = Column(String)
    category = Column(String)
    alt_text = Column(String, nullable=True)
    featured = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CmsTestimonials(Base):
    __tablename__ = "cms_testimonials"

    id = Column(Integer, primary_key=True, autoincrement=True)
    client_name = Column(String)
    event_category = Column(String, nullable=True)
    rating = Column(Integer, nullable=True)
    review_text = Column(String, nullable=True)
    photo_url = Column(String, nullable=True)
    featured = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CrmLeads(Base):
    __tablename__ = "crm_leads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String)
    email = Column(String)
    phone = Column(String, nullable=True)
    event_category = Column(String, nullable=True)
    event_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    guest_count = Column(Integer, nullable=True)
    budget_range = Column(String, nullable=True)
    message = Column(String, nullable=True)
    package_interest = Column(String, nullable=True)
    status = Column(String, nullable=True)
    source = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EventBookings(Base):
    __tablename__ = "event_bookings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    client_id = Column(Integer, nullable=True)
    package_id = Column(Integer, nullable=True)
    event_date_dt = Column(DateTime, server_default=text_sql("now()"))
    event_category = Column(String, nullable=True)
    venue = Column(String, nullable=True)
    consultation_slot_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    payment_status = Column(String, nullable=True)
    timeline_milestones = Column(String, nullable=True)
    notes = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ServicePackages(Base):
    __tablename__ = "service_packages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    price = Column(Float)
    description = Column(String, nullable=True)
    features = Column(String, nullable=True)
    featured = Column(Integer, nullable=True)
    active = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    full_name = Column(String, nullable=True)
    role = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


