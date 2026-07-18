from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if isinstance(date_string, datetime):
        return date_string
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_crm_leads(
    request: Request,
    db: Session,
):

    query = db.query(models.CrmLeads)

    crm_leads_all = query.all()
    crm_leads_all = (
        [new_data.to_dict() for new_data in crm_leads_all]
        if crm_leads_all
        else crm_leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_leads_all": crm_leads_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_calendar_slots(
    request: Request,
    db: Session,
):

    query = db.query(models.CalendarSlots)

    calendar_slots_all = query.all()
    calendar_slots_all = (
        [new_data.to_dict() for new_data in calendar_slots_all]
        if calendar_slots_all
        else calendar_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calendar_slots_all": calendar_slots_all},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJuYW5pc2FuZGVlcDg3NkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICIyNjc5ZjBhMjA1ZWU0ZTk4YWFhOWU1OWQ3MTNmY2ZlNSIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJTYW5kZWVwIiwgInNpZ251cF9xdWVzdGlvbiI6IDMsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzg0OTg2OTQ2LCAiZXhwaXJ5X3RpbWUiOiAxNzg0OTg2OTQ2fWff_n7FWNxzvk1L6MQHiDJ9VIiEkjAagiW8PwfDVY-bhJw2xYrzsffW1ZZEsuBRz1vbzemb6EWiPP2C2foCGgI",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_525ee62d97774878b6da2975d0704250",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_cms_testimonials(
    request: Request,
    db: Session,
):

    query = db.query(models.CmsTestimonials)

    cms_testimonials_all = query.all()
    cms_testimonials_all = (
        [new_data.to_dict() for new_data in cms_testimonials_all]
        if cms_testimonials_all
        else cms_testimonials_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_testimonials_all": cms_testimonials_all},
    }
    return res


async def get_cms_testimonials_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsTestimonials)
    query = query.filter(and_(models.CmsTestimonials.id == id))

    cms_testimonials_one = query.first()

    cms_testimonials_one = (
        (
            cms_testimonials_one.to_dict()
            if hasattr(cms_testimonials_one, "to_dict")
            else vars(cms_testimonials_one)
        )
        if cms_testimonials_one
        else cms_testimonials_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_testimonials_one": cms_testimonials_one},
    }
    return res


async def post_cms_testimonials(
    request: Request,
    db: Session,
    raw_data: schemas.PostCmsTestimonials,
):
    client_name: str = raw_data.client_name
    event_category: str = raw_data.event_category
    rating: Union[int, float] = raw_data.rating
    review_text: str = raw_data.review_text
    photo_url: str = raw_data.photo_url
    featured: Union[int, float] = raw_data.featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rating": rating,
        "featured": featured,
        "photo_url": photo_url,
        "client_name": client_name,
        "review_text": review_text,
        "created_at_dt": created_at_dt,
        "event_category": event_category,
    }
    new_cms_testimonials = models.CmsTestimonials(**record_to_be_added)
    db.add(new_cms_testimonials)
    db.commit()
    db.refresh(new_cms_testimonials)
    cms_testimonials_inserted_record = new_cms_testimonials.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_testimonials_inserted_record": cms_testimonials_inserted_record},
    }
    return res


async def put_cms_testimonials_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCmsTestimonialsId,
):
    id: str = raw_data.id
    client_name: str = raw_data.client_name
    event_category: str = raw_data.event_category
    rating: Union[int, float] = raw_data.rating
    review_text: str = raw_data.review_text
    photo_url: str = raw_data.photo_url
    featured: Union[int, float] = raw_data.featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CmsTestimonials)
    query = query.filter(and_(models.CmsTestimonials.id == id))
    cms_testimonials_edited_record = query.first()

    if cms_testimonials_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "featured": featured,
            "photo_url": photo_url,
            "client_name": client_name,
            "review_text": review_text,
            "created_at_dt": created_at_dt,
            "event_category": event_category,
        }.items():
            setattr(cms_testimonials_edited_record, key, value)

        db.commit()

        db.refresh(cms_testimonials_edited_record)

        cms_testimonials_edited_record = (
            cms_testimonials_edited_record.to_dict()
            if hasattr(cms_testimonials_edited_record, "to_dict")
            else vars(cms_testimonials_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_testimonials_edited_record": cms_testimonials_edited_record},
    }
    return res


async def delete_cms_testimonials_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsTestimonials)
    query = query.filter(and_(models.CmsTestimonials.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cms_testimonials_deleted = record_to_delete.to_dict()
    else:
        cms_testimonials_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_testimonials_deleted": cms_testimonials_deleted},
    }
    return res


async def get_service_packages(
    request: Request,
    db: Session,
):

    query = db.query(models.ServicePackages)

    service_packages_all = query.all()
    service_packages_all = (
        [new_data.to_dict() for new_data in service_packages_all]
        if service_packages_all
        else service_packages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_packages_all": service_packages_all},
    }
    return res


async def get_cms_blog_posts(
    request: Request,
    db: Session,
):

    query = db.query(models.CmsBlogPosts)

    cms_blog_posts_all = query.all()
    cms_blog_posts_all = (
        [new_data.to_dict() for new_data in cms_blog_posts_all]
        if cms_blog_posts_all
        else cms_blog_posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_blog_posts_all": cms_blog_posts_all},
    }
    return res


async def get_cms_blog_posts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsBlogPosts)
    query = query.filter(and_(models.CmsBlogPosts.id == id))

    cms_blog_posts_one = query.first()

    cms_blog_posts_one = (
        (
            cms_blog_posts_one.to_dict()
            if hasattr(cms_blog_posts_one, "to_dict")
            else vars(cms_blog_posts_one)
        )
        if cms_blog_posts_one
        else cms_blog_posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_blog_posts_one": cms_blog_posts_one},
    }
    return res


async def post_cms_blog_posts(
    request: Request,
    db: Session,
    raw_data: schemas.PostCmsBlogPosts,
):
    title: str = raw_data.title
    slug: str = raw_data.slug
    content_rich_text: str = raw_data.content_rich_text
    cover_image_url: str = raw_data.cover_image_url
    tags: str = raw_data.tags
    meta_description: str = raw_data.meta_description
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    author: str = raw_data.author
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "slug": slug,
        "tags": tags,
        "title": title,
        "author": author,
        "created_at_dt": created_at_dt,
        "cover_image_url": cover_image_url,
        "published_at_dt": published_at_dt,
        "meta_description": meta_description,
        "content_rich_text": content_rich_text,
    }
    new_cms_blog_posts = models.CmsBlogPosts(**record_to_be_added)
    db.add(new_cms_blog_posts)
    db.commit()
    db.refresh(new_cms_blog_posts)
    cms_blog_posts_inserted_record = new_cms_blog_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_blog_posts_inserted_record": cms_blog_posts_inserted_record},
    }
    return res


async def put_cms_blog_posts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCmsBlogPostsId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    slug: str = raw_data.slug
    content_rich_text: str = raw_data.content_rich_text
    cover_image_url: str = raw_data.cover_image_url
    tags: str = raw_data.tags
    meta_description: str = raw_data.meta_description
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    author: str = raw_data.author
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CmsBlogPosts)
    query = query.filter(and_(models.CmsBlogPosts.id == id))
    cms_blog_posts_edited_record = query.first()

    if cms_blog_posts_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "tags": tags,
            "title": title,
            "author": author,
            "created_at_dt": created_at_dt,
            "cover_image_url": cover_image_url,
            "published_at_dt": published_at_dt,
            "meta_description": meta_description,
            "content_rich_text": content_rich_text,
        }.items():
            setattr(cms_blog_posts_edited_record, key, value)

        db.commit()

        db.refresh(cms_blog_posts_edited_record)

        cms_blog_posts_edited_record = (
            cms_blog_posts_edited_record.to_dict()
            if hasattr(cms_blog_posts_edited_record, "to_dict")
            else vars(cms_blog_posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_blog_posts_edited_record": cms_blog_posts_edited_record},
    }
    return res


async def put_cms_gallery_images_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCmsGalleryImagesId,
):
    id: str = raw_data.id
    cloudinary_url: str = raw_data.cloudinary_url
    category: str = raw_data.category
    alt_text: str = raw_data.alt_text
    featured: Union[int, float] = raw_data.featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CmsGalleryImages)
    query = query.filter(and_(models.CmsGalleryImages.id == id))
    cms_gallery_images_edited_record = query.first()

    if cms_gallery_images_edited_record:
        for key, value in {
            "id": id,
            "alt_text": alt_text,
            "category": category,
            "featured": featured,
            "created_at_dt": created_at_dt,
            "cloudinary_url": cloudinary_url,
        }.items():
            setattr(cms_gallery_images_edited_record, key, value)

        db.commit()

        db.refresh(cms_gallery_images_edited_record)

        cms_gallery_images_edited_record = (
            cms_gallery_images_edited_record.to_dict()
            if hasattr(cms_gallery_images_edited_record, "to_dict")
            else vars(cms_gallery_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_gallery_images_edited_record": cms_gallery_images_edited_record},
    }
    return res


async def get_event_bookings(
    request: Request,
    db: Session,
):

    query = db.query(models.EventBookings)

    event_bookings_all = query.all()
    event_bookings_all = (
        [new_data.to_dict() for new_data in event_bookings_all]
        if event_bookings_all
        else event_bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_bookings_all": event_bookings_all},
    }
    return res


async def get_event_bookings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EventBookings)
    query = query.filter(and_(models.EventBookings.id == id))

    event_bookings_one = query.first()

    event_bookings_one = (
        (
            event_bookings_one.to_dict()
            if hasattr(event_bookings_one, "to_dict")
            else vars(event_bookings_one)
        )
        if event_bookings_one
        else event_bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_bookings_one": event_bookings_one},
    }
    return res


async def post_event_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostEventBookings,
):
    client_id: Union[int, float] = raw_data.client_id
    package_id: Union[int, float] = raw_data.package_id
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    event_category: str = raw_data.event_category
    venue: str = raw_data.venue
    consultation_slot_dt: str = convert_to_datetime(raw_data.consultation_slot_dt)
    payment_status: str = raw_data.payment_status
    timeline_milestones: str = raw_data.timeline_milestones
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "venue": venue,
        "client_id": client_id,
        "package_id": package_id,
        "created_at_dt": created_at_dt,
        "event_date_dt": event_date_dt,
        "event_category": event_category,
        "payment_status": payment_status,
        "timeline_milestones": timeline_milestones,
        "consultation_slot_dt": consultation_slot_dt,
    }
    new_event_bookings = models.EventBookings(**record_to_be_added)
    db.add(new_event_bookings)
    db.commit()
    db.refresh(new_event_bookings)
    event_bookings_inserted_record = new_event_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_bookings_inserted_record": event_bookings_inserted_record},
    }
    return res


async def put_event_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEventBookingsId,
):
    id: str = raw_data.id
    client_id: Union[int, float] = raw_data.client_id
    package_id: Union[int, float] = raw_data.package_id
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    event_category: str = raw_data.event_category
    venue: str = raw_data.venue
    consultation_slot_dt: str = convert_to_datetime(raw_data.consultation_slot_dt)
    payment_status: str = raw_data.payment_status
    timeline_milestones: str = raw_data.timeline_milestones
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.EventBookings)
    query = query.filter(and_(models.EventBookings.id == id))
    event_bookings_edited_record = query.first()

    if event_bookings_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "venue": venue,
            "client_id": client_id,
            "package_id": package_id,
            "created_at_dt": created_at_dt,
            "event_date_dt": event_date_dt,
            "event_category": event_category,
            "payment_status": payment_status,
            "timeline_milestones": timeline_milestones,
            "consultation_slot_dt": consultation_slot_dt,
        }.items():
            setattr(event_bookings_edited_record, key, value)

        db.commit()

        db.refresh(event_bookings_edited_record)

        event_bookings_edited_record = (
            event_bookings_edited_record.to_dict()
            if hasattr(event_bookings_edited_record, "to_dict")
            else vars(event_bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_bookings_edited_record": event_bookings_edited_record},
    }
    return res


async def post_cms_gallery_images(
    request: Request,
    db: Session,
    raw_data: schemas.PostCmsGalleryImages,
):
    cloudinary_url: str = raw_data.cloudinary_url
    category: str = raw_data.category
    alt_text: str = raw_data.alt_text
    featured: Union[int, float] = raw_data.featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "alt_text": alt_text,
        "category": category,
        "featured": featured,
        "created_at_dt": created_at_dt,
        "cloudinary_url": cloudinary_url,
    }
    new_cms_gallery_images = models.CmsGalleryImages(**record_to_be_added)
    db.add(new_cms_gallery_images)
    db.commit()
    db.refresh(new_cms_gallery_images)
    cms_gallery_images_inserted_record = new_cms_gallery_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "cms_gallery_images_inserted_record": cms_gallery_images_inserted_record
        },
    }
    return res


async def get_user_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def get_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def post_user_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    phone: str = raw_data.phone
    avatar_url: str = raw_data.avatar_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "phone": phone,
        "user_id": user_id,
        "full_name": full_name,
        "avatar_url": avatar_url,
        "created_at_dt": created_at_dt,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def put_user_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    phone: str = raw_data.phone
    avatar_url: str = raw_data.avatar_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "phone": phone,
            "user_id": user_id,
            "full_name": full_name,
            "avatar_url": avatar_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def delete_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def get_calendar_slots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CalendarSlots)
    query = query.filter(and_(models.CalendarSlots.id == id))

    calendar_slots_one = query.first()

    calendar_slots_one = (
        (
            calendar_slots_one.to_dict()
            if hasattr(calendar_slots_one, "to_dict")
            else vars(calendar_slots_one)
        )
        if calendar_slots_one
        else calendar_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calendar_slots_one": calendar_slots_one},
    }
    return res


async def get_cms_gallery_images(
    request: Request,
    db: Session,
):

    query = db.query(models.CmsGalleryImages)

    cms_gallery_images_all = query.all()
    cms_gallery_images_all = (
        [new_data.to_dict() for new_data in cms_gallery_images_all]
        if cms_gallery_images_all
        else cms_gallery_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_gallery_images_all": cms_gallery_images_all},
    }
    return res


async def post_calendar_slots(
    request: Request,
    db: Session,
    raw_data: schemas.PostCalendarSlots,
):
    slot_start_dt: str = convert_to_datetime(raw_data.slot_start_dt)
    slot_end_dt: str = convert_to_datetime(raw_data.slot_end_dt)
    booked: Union[int, float] = raw_data.booked
    booking_id: Union[int, float] = raw_data.booking_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "booked": booked,
        "booking_id": booking_id,
        "slot_end_dt": slot_end_dt,
        "created_at_dt": created_at_dt,
        "slot_start_dt": slot_start_dt,
    }
    new_calendar_slots = models.CalendarSlots(**record_to_be_added)
    db.add(new_calendar_slots)
    db.commit()
    db.refresh(new_calendar_slots)
    calendar_slots_inserted_record = new_calendar_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calendar_slots_inserted_record": calendar_slots_inserted_record},
    }
    return res


async def get_cms_gallery_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsGalleryImages)
    query = query.filter(and_(models.CmsGalleryImages.id == id))

    cms_gallery_images_one = query.first()

    cms_gallery_images_one = (
        (
            cms_gallery_images_one.to_dict()
            if hasattr(cms_gallery_images_one, "to_dict")
            else vars(cms_gallery_images_one)
        )
        if cms_gallery_images_one
        else cms_gallery_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_gallery_images_one": cms_gallery_images_one},
    }
    return res


async def put_calendar_slots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCalendarSlotsId,
):
    id: str = raw_data.id
    slot_start_dt: str = convert_to_datetime(raw_data.slot_start_dt)
    slot_end_dt: str = convert_to_datetime(raw_data.slot_end_dt)
    booked: Union[int, float] = raw_data.booked
    booking_id: Union[int, float] = raw_data.booking_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CalendarSlots)
    query = query.filter(and_(models.CalendarSlots.id == id))
    calendar_slots_edited_record = query.first()

    if calendar_slots_edited_record:
        for key, value in {
            "id": id,
            "booked": booked,
            "booking_id": booking_id,
            "slot_end_dt": slot_end_dt,
            "created_at_dt": created_at_dt,
            "slot_start_dt": slot_start_dt,
        }.items():
            setattr(calendar_slots_edited_record, key, value)

        db.commit()

        db.refresh(calendar_slots_edited_record)

        calendar_slots_edited_record = (
            calendar_slots_edited_record.to_dict()
            if hasattr(calendar_slots_edited_record, "to_dict")
            else vars(calendar_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calendar_slots_edited_record": calendar_slots_edited_record},
    }
    return res


async def delete_event_bookings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EventBookings)
    query = query.filter(and_(models.EventBookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        event_bookings_deleted = record_to_delete.to_dict()
    else:
        event_bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_bookings_deleted": event_bookings_deleted},
    }
    return res


async def delete_calendar_slots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CalendarSlots)
    query = query.filter(and_(models.CalendarSlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        calendar_slots_deleted = record_to_delete.to_dict()
    else:
        calendar_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calendar_slots_deleted": calendar_slots_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """ix5i0XMHc6S_quvKjSpt0xTVSn5dsBFQtPNFny2-OFk=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def delete_cms_blog_posts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsBlogPosts)
    query = query.filter(and_(models.CmsBlogPosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cms_blog_posts_deleted = record_to_delete.to_dict()
    else:
        cms_blog_posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_blog_posts_deleted": cms_blog_posts_deleted},
    }
    return res


async def delete_cms_gallery_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CmsGalleryImages)
    query = query.filter(and_(models.CmsGalleryImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cms_gallery_images_deleted = record_to_delete.to_dict()
    else:
        cms_gallery_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cms_gallery_images_deleted": cms_gallery_images_deleted},
    }
    return res


async def get_service_packages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ServicePackages)
    query = query.filter(and_(models.ServicePackages.id == id))

    service_packages_one = query.first()

    service_packages_one = (
        (
            service_packages_one.to_dict()
            if hasattr(service_packages_one, "to_dict")
            else vars(service_packages_one)
        )
        if service_packages_one
        else service_packages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_packages_one": service_packages_one},
    }
    return res


async def post_service_packages(
    request: Request,
    db: Session,
    raw_data: schemas.PostServicePackages,
):
    name: str = raw_data.name
    price: float = raw_data.price
    description: str = raw_data.description
    features: str = raw_data.features
    featured: Union[int, float] = raw_data.featured
    active: Union[int, float] = raw_data.active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "active": active,
        "featured": featured,
        "features": features,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_service_packages = models.ServicePackages(**record_to_be_added)
    db.add(new_service_packages)
    db.commit()
    db.refresh(new_service_packages)
    service_packages_inserted_record = new_service_packages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_packages_inserted_record": service_packages_inserted_record},
    }
    return res


async def put_service_packages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutServicePackagesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    price: float = raw_data.price
    description: str = raw_data.description
    features: str = raw_data.features
    featured: Union[int, float] = raw_data.featured
    active: Union[int, float] = raw_data.active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ServicePackages)
    query = query.filter(and_(models.ServicePackages.id == id))
    service_packages_edited_record = query.first()

    if service_packages_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "active": active,
            "featured": featured,
            "features": features,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(service_packages_edited_record, key, value)

        db.commit()

        db.refresh(service_packages_edited_record)

        service_packages_edited_record = (
            service_packages_edited_record.to_dict()
            if hasattr(service_packages_edited_record, "to_dict")
            else vars(service_packages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_packages_edited_record": service_packages_edited_record},
    }
    return res


async def delete_service_packages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ServicePackages)
    query = query.filter(and_(models.ServicePackages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        service_packages_deleted = record_to_delete.to_dict()
    else:
        service_packages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_packages_deleted": service_packages_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_crm_leads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CrmLeads)
    query = query.filter(and_(models.CrmLeads.id == id))

    crm_leads_one = query.first()

    crm_leads_one = (
        (
            crm_leads_one.to_dict()
            if hasattr(crm_leads_one, "to_dict")
            else vars(crm_leads_one)
        )
        if crm_leads_one
        else crm_leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_leads_one": crm_leads_one},
    }
    return res


async def post_crm_leads(
    request: Request,
    db: Session,
    raw_data: schemas.PostCrmLeads,
):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    event_category: str = raw_data.event_category
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    guest_count: Union[int, float] = raw_data.guest_count
    budget_range: str = raw_data.budget_range
    message: str = raw_data.message
    package_interest: str = raw_data.package_interest
    status: str = raw_data.status
    source: str = raw_data.source
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "source": source,
        "status": status,
        "message": message,
        "full_name": full_name,
        "guest_count": guest_count,
        "budget_range": budget_range,
        "created_at_dt": created_at_dt,
        "event_date_dt": event_date_dt,
        "event_category": event_category,
        "package_interest": package_interest,
    }
    new_crm_leads = models.CrmLeads(**record_to_be_added)
    db.add(new_crm_leads)
    db.commit()
    db.refresh(new_crm_leads)
    crm_leads_inserted_record = new_crm_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_leads_inserted_record": crm_leads_inserted_record},
    }
    return res


async def put_crm_leads_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCrmLeadsId,
):
    id: str = raw_data.id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    event_category: str = raw_data.event_category
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    guest_count: Union[int, float] = raw_data.guest_count
    budget_range: str = raw_data.budget_range
    message: str = raw_data.message
    package_interest: str = raw_data.package_interest
    status: str = raw_data.status
    source: str = raw_data.source
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CrmLeads)
    query = query.filter(and_(models.CrmLeads.id == id))
    crm_leads_edited_record = query.first()

    if crm_leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "source": source,
            "status": status,
            "message": message,
            "full_name": full_name,
            "guest_count": guest_count,
            "budget_range": budget_range,
            "created_at_dt": created_at_dt,
            "event_date_dt": event_date_dt,
            "event_category": event_category,
            "package_interest": package_interest,
        }.items():
            setattr(crm_leads_edited_record, key, value)

        db.commit()

        db.refresh(crm_leads_edited_record)

        crm_leads_edited_record = (
            crm_leads_edited_record.to_dict()
            if hasattr(crm_leads_edited_record, "to_dict")
            else vars(crm_leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_leads_edited_record": crm_leads_edited_record},
    }
    return res


async def delete_crm_leads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CrmLeads)
    query = query.filter(and_(models.CrmLeads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        crm_leads_deleted = record_to_delete.to_dict()
    else:
        crm_leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_leads_deleted": crm_leads_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ix5i0XMHc6S_quvKjSpt0xTVSn5dsBFQtPNFny2-OFk="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ix5i0XMHc6S_quvKjSpt0xTVSn5dsBFQtPNFny2-OFk="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
