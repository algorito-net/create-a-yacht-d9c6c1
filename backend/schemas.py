from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Generic, List, Optional, TypeVar

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)

# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------

class YachtType(str, Enum):
    sailboat = "sailboat"
    motorboat = "motorboat"
    catamaran = "catamaran"
    superyacht = "superyacht"
    gulet = "gulet"
    speedboat = "speedboat"


class YachtStatus(str, Enum):
    available = "available"
    booked = "booked"
    maintenance = "maintenance"
    unavailable = "unavailable"


class BookingStatus(str, Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"


class UserRole(str, Enum):
    customer = "customer"
    admin = "admin"
    staff = "staff"


# ---------------------------------------------------------------------------
# Generic TypeVar for PaginatedResponse
# ---------------------------------------------------------------------------

T = TypeVar("T")


# ---------------------------------------------------------------------------
# Yacht Schemas
# ---------------------------------------------------------------------------

class YachtBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(
        ...,
        min_length=2,
        max_length=120,
        description="Name of the yacht",
        examples=["Sea Breeze", "Ocean Pearl"],
    )
    description: Optional[str] = Field(
        None,
        max_length=4000,
        description="Detailed description of the yacht",
    )
    yacht_type: YachtType = Field(
        ...,
        description="Type/category of the yacht",
    )
    status: YachtStatus = Field(
        default=YachtStatus.available,
        description="Current availability status",
    )
    length_ft: Decimal = Field(
        ...,
        gt=Decimal("0"),
        le=Decimal("500"),
        decimal_places=1,
        description="Length of the yacht in feet",
    )
    capacity: int = Field(
        ...,
        ge=1,
        le=500,
        description="Maximum guest capacity",
    )
    cabins: int = Field(
        ...,
        ge=0,
        le=50,
        description="Number of cabins",
    )
    bathrooms: int = Field(
        ...,
        ge=0,
        le=50,
        description="Number of bathrooms",
    )
    price_per_day: Decimal = Field(
        ...,
        gt=Decimal("0"),
        decimal_places=2,
        description="Rental price per day in USD",
    )
    location: str = Field(
        ...,
        min_length=2,
        max_length=200,
        description="Home port / location of the yacht",
    )
    manufacturer: Optional[str] = Field(
        None,
        max_length=120,
        description="Yacht manufacturer / builder",
    )
    year_built: Optional[int] = Field(
        None,
        ge=1900,
        description="Year the yacht was built",
    )
    crew_included: bool = Field(
        default=False,
        description="Whether a professional crew is included in the rental",
    )
    amenities: Optional[List[str]] = Field(
        default_factory=list,
        description="List of amenities (e.g. WiFi, BBQ, Jacuzzi)",
    )
    images: Optional[List[str]] = Field(
        default_factory=list,
        description="List of image URLs for the yacht",
    )
    thumbnail_url: Optional[str] = Field(
        None,
        max_length=500,
        description="Primary thumbnail image URL",
    )

    @field_validator("year_built")
    @classmethod
    def year_built_not_future(cls, v: Optional[int]) -> Optional[int]:
        if v is not None:
            current_year = datetime.utcnow().year
            if v > current_year:
                raise ValueError(
                    f"year_built cannot be in the future (got {v}, current year is {current_year})"
                )
        return v

    @field_validator("images", "amenities", mode="before")
    @classmethod
    def ensure_list(cls, v):
        if v is None:
            return []
        return v


class YachtCreate(YachtBase):
    model_config = ConfigDict(from_attributes=True)


class YachtUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: Optional[str] = Field(None, min_length=2, max_length=120)
    description: Optional[str] = Field(None, max_length=4000)
    yacht_type: Optional[YachtType] = None
    status: Optional[YachtStatus] = None
    length_ft: Optional[Decimal] = Field(None, gt=Decimal("0"), le=Decimal("500"), decimal_places=1)
    capacity: Optional[int] = Field(None, ge=1, le=500)
    cabins: Optional[int] = Field(None, ge=0, le=50)
    bathrooms: Optional[int] = Field(None, ge=0, le=50)
    price_per_day: Optional[Decimal] = Field(None, gt=Decimal("0"), decimal_places=2)
    location: Optional[str] = Field(None, min_length=2, max_length=200)
    manufacturer: Optional[str] = Field(None, max_length=120)
    year_built: Optional[int] = Field(None, ge=1900)
    crew_included: Optional[bool] = None
    amenities: Optional[List[str]] = None
    images: Optional[List[str]] = None
    thumbnail_url: Optional[str] = Field(None, max_length=500)

    @field_validator("year_built")
    @classmethod
    def year_built_not_future(cls, v: Optional[int]) -> Optional[int]:
        if v is not None:
            current_year = datetime.utcnow().year
            if v > current_year:
                raise ValueError(
                    f"year_built cannot be in the future (got {v}, current year is {current_year})"
                )
        return v


class YachtResponse(YachtBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str = Field(..., description="URL-friendly identifier")
    average_rating: Optional[Decimal] = Field(
        None,
        ge=Decimal("0"),
        le=Decimal("5"),
        decimal_places=2,
        description="Average customer rating out of 5",
    )
    total_reviews: int = Field(default=0, description="Total number of reviews")
    created_at: datetime
    updated_at: datetime


# ---------------------------------------------------------------------------
# Booking Schemas
# ---------------------------------------------------------------------------

MAX_BOOKING_DAYS = 30
MIN_BOOKING_DAYS = 1


class BookingBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    yacht_id: int = Field(..., gt=0, description="ID of the yacht to book")
    start_date: date = Field(..., description="Start date of the rental (inclusive)")
    end_date: date = Field(..., description="End date of the rental (inclusive)")
    guest_count: int = Field(..., ge=1, description="Number of guests")
    special_requests: Optional[str] = Field(
        None,
        max_length=2000,
        description="Any special requests or notes from the customer",
    )

    @field_validator("start_date")
    @classmethod
    def start_date_not_past(cls, v: date) -> date:
        today = datetime.utcnow().date()
        if v < today:
            raise ValueError("start_date cannot be in the past")
        return v

    @model_validator(mode="after")
    def validate_date_range(self) -> "BookingBase":
        start = self.start_date
        end = self.end_date

        if end <= start:
            raise ValueError("end_date must be strictly after start_date")

        duration = (end - start).days
        if duration < MIN_BOOKING_DAYS:
            raise ValueError(
                f"Booking must be at least {MIN_BOOKING_DAYS} day(s) long"
            )
        if duration > MAX_BOOKING_DAYS:
            raise ValueError(
                f"Booking cannot exceed {MAX_BOOKING_DAYS} days (requested {duration} days)"
            )

        return self


class BookingCreate(BookingBase):
    model_config = ConfigDict(from_attributes=True)


class BookingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    yacht_id: int
    user_id: int
    start_date: date
    end_date: date
    guest_count: int
    special_requests: Optional[str]
    status: BookingStatus
    total_price: Decimal = Field(..., decimal_places=2, description="Total rental cost in USD")
    duration_days: int = Field(..., description="Number of rental days")
    created_at: datetime
    updated_at: datetime
    yacht: Optional[YachtResponse] = None


class BookingStatusUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    status: BookingStatus = Field(..., description="New booking status")
    reason: Optional[str] = Field(
        None,
        max_length=500,
        description="Reason for status change (e.g. cancellation reason)",
    )


# ---------------------------------------------------------------------------
# User / Auth Schemas
# ---------------------------------------------------------------------------

class UserCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Password (min 8 characters)",
    )
    first_name: str = Field(..., min_length=1, max_length=80, description="First name")
    last_name: str = Field(..., min_length=1, max_length=80, description="Last name")
    phone: Optional[str] = Field(
        None,
        max_length=30,
        description="Phone number including country code",
    )

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        errors: List[str] = []
        if not any(c.isupper() for c in v):
            errors.append("at least one uppercase letter")
        if not any(c.islower() for c in v):
            errors.append("at least one lowercase letter")
        if not any(c.isdigit() for c in v):
            errors.append("at least one digit")
        if errors:
            raise ValueError(
                "Password must contain: " + ", ".join(errors)
            )
        return v

    @field_validator("email")
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        return v.lower().strip()


class UserLogin(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    email: EmailStr = Field(..., description="Registered email address")
    password: str = Field(..., min_length=1, description="Account password")

    @field_validator("email")
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        return v.lower().strip()


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    first_name: str
    last_name: str
    phone: Optional[str]
    role: UserRole
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class UserUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    first_name: Optional[str] = Field(None, min_length=1, max_length=80)
    last_name: Optional[str] = Field(None, min_length=1, max_length=80)
    phone: Optional[str] = Field(None, max_length=30)


class UserPasswordChange(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    current_password: str = Field(..., min_length=1)
    new_password: str = Field(..., min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        errors: List[str] = []
        if not any(c.isupper() for c in v):
            errors.append("at least one uppercase letter")
        if not any(c.islower() for c in v):
            errors.append("at least one lowercase letter")
        if not any(c.isdigit() for c in v):
            errors.append("at least one digit")
        if errors:
            raise ValueError("Password must contain: " + ", ".join(errors))
        return v


# ---------------------------------------------------------------------------
# Token / Auth Schemas
# ---------------------------------------------------------------------------

class Token(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    access_token: str = Field(..., description="JWT access token")
    refresh_token: Optional[str] = Field(None, description="JWT refresh token")
    token_type: str = Field(default="bearer", description="Token type")
    expires_in: int = Field(..., description="Access token expiry in seconds")


class TokenData(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: Optional[int] = None
    email: Optional[str] = None
    role: Optional[UserRole] = None
    exp: Optional[int] = None


class TokenRefresh(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    refresh_token: str = Field(..., description="A valid refresh token")


# ---------------------------------------------------------------------------
# Contact Form Schema
# ---------------------------------------------------------------------------

class ContactForm(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(
        ...,
        min_length=2,
        max_length=120,
        description="Sender's full name",
    )
    email: EmailStr = Field(..., description="Sender's email address")
    phone: Optional[str] = Field(
        None,
        max_length=30,
        description="Optional phone number",
    )
    subject: str = Field(
        ...,
        min_length=4,
        max_length=200,
        description="Message subject",
    )
    message: str = Field(
        ...,
        min_length=10,
        max_length=5000,
        description="Message body",
    )
    yacht_id: Optional[int] = Field(
        None,
        gt=0,
        description="Optional: ID of the yacht the inquiry is about",
    )
    preferred_contact: Optional[str] = Field(
        default="email",
        description="Preferred method of contact: 'email' or 'phone'",
    )

    @field_validator("email")
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        return v.lower().strip()

    @field_validator("preferred_contact")
    @classmethod
    def validate_preferred_contact(cls, v: Optional[str]) -> Optional[str]:
        allowed = {"email", "phone"}
        if v is not None and v not in allowed:
            raise ValueError(f"preferred_contact must be one of: {', '.join(sorted(allowed))}")
        return v

    @model_validator(mode="after")
    def phone_required_if_preferred(self) -> "ContactForm":
        if self.preferred_contact == "phone" and not self.phone:
            raise ValueError(
                "phone is required when preferred_contact is 'phone'"
            )
        return self


class ContactFormResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    subject: str
    created_at: datetime
    is_resolved: bool = False


# ---------------------------------------------------------------------------
# Review Schemas
# ---------------------------------------------------------------------------

class ReviewBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5 stars")
    title: Optional[str] = Field(None, min_length=2, max_length=120)
    body: Optional[str] = Field(None, max_length=3000)


class ReviewCreate(ReviewBase):
    model_config = ConfigDict(from_attributes=True)

    yacht_id: int = Field(..., gt=0)
    booking_id: int = Field(..., gt=0)


class ReviewResponse(ReviewBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    yacht_id: int
    user_id: int
    booking_id: int
    created_at: datetime
    user: Optional[UserResponse] = None


# ---------------------------------------------------------------------------
# Pagination / Generic Response Schemas
# ---------------------------------------------------------------------------

class PaginationParams(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    page: int = Field(default=1, ge=1, description="Page number (1-indexed)")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.page_size

    @property
    def limit(self) -> int:
        return self.page_size


class PaginatedResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(from_attributes=True)

    items: List[T] = Field(..., description="List of items for the current page")
    total: int = Field(..., ge=0, description="Total number of items across all pages")
    page: int = Field(..., ge=1, description="Current page number")
    page_size: int = Field(..., ge=1, description="Number of items per page")
    total_pages: int = Field(..., ge=0, description="Total number of pages")
    has_next: bool = Field(..., description="Whether a next page exists")
    has_previous: bool = Field(..., description="Whether a previous page exists")

    @classmethod
    def create(
        cls,
        items: List[T],
        total: int,
        page: int,
        page_size: int,
    ) -> "PaginatedResponse[T]":
        total_pages = max(1, -(-total // page_size))  # ceiling division
        return cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
            has_next=page < total_pages,
            has_previous=page > 1,
        )


# ---------------------------------------------------------------------------
# Yacht Search / Filter Schema
# ---------------------------------------------------------------------------

class YachtSearchParams(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    yacht_type: Optional[YachtType] = None
    location: Optional[str] = Field(None, max_length=200)
    min_capacity: Optional[int] = Field(None, ge=1)
    max_capacity: Optional[int] = Field(None, ge=1)
    min_price: Optional[Decimal] = Field(None, gt=Decimal("0"), decimal_places=2)
    max_price: Optional[Decimal] = Field(None, gt=Decimal("0"), decimal_places=2)
    min_length_ft: Optional[Decimal] = Field(None, gt=Decimal("0"), decimal_places=1)
    max_length_ft: Optional[Decimal] = Field(None, gt=Decimal("0"), decimal_places=1)
    crew_included: Optional[bool] = None
    available_from: Optional[date] = None
    available_to: Optional[date] = None
    sort_by: Optional[str] = Field(
        default="created_at",
        description="Field to sort by (price_per_day, length_ft, capacity, created_at)",
    )
    sort_order: Optional[str] = Field(
        default="desc",
        description="Sort direction: 'asc' or 'desc'",
    )

    @field_validator("sort_by")
    @classmethod
    def validate_sort_by(cls, v: Optional[str]) -> Optional[str]:
        allowed_fields = {
            "price_per_day", "length_ft", "capacity",
            "created_at", "year_built", "average_rating",
        }
        if v is not None and v not in allowed_fields:
            raise ValueError(
                f"sort_by must be one of: {', '.join(sorted(allowed_fields))}"
            )
        return v

    @field_validator("sort_order")
    @classmethod
    def validate_sort_order(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and v not in {"asc", "desc"}:
            raise ValueError("sort_order must be 'asc' or 'desc'")
        return v

    @model_validator(mode="after")
    def validate_price_range(self) -> "YachtSearchParams":
        if (
            self.min_price is not None
            and self.max_price is not None
            and self.min_price > self.max_price
        ):
            raise ValueError("min_price cannot be greater than max_price")
        if (
            self.min_capacity is not None
            and self.max_capacity is not None
            and self.min_capacity > self.max_capacity
        ):
            raise ValueError("min_capacity cannot be greater than max_capacity")
        if (
            self.available_from is not None
            and self.available_to is not None
            and self.available_from >= self.available_to
        ):
            raise ValueError("available_from must be before available_to")
        return self


# ---------------------------------------------------------------------------
# Health Check Schema
# ---------------------------------------------------------------------------

class HealthResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    status: str = Field(..., description="Service status: 'ok' or 'degraded'")
    version: str = Field(..., description="Application version")
    environment: str = Field(..., description="Deployment environment")
    database: str = Field(..., description="Database connectivity status")
    timestamp: datetime = Field(..., description="Server UTC timestamp")