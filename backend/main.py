import re
import os
import logging
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from typing import AsyncGenerator, Optional, List

from fastapi import FastAPI, HTTPException, Depends, Query, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi

import jwt
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, EmailStr, Field, field_validator
from sqlalchemy import select, func, and_, or_

from app.database import engine, get_db, Base
from app.models import Yacht, Booking, ContactMessage, User

# ─── Logging ────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO").upper(), logging.INFO),
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger("yacht_rental")

# ─── Constants ───────────────────────────────────────────────────────────────

SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-production-use-a-long-random-string")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours
APP_VERSION = "1.0.0"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# ─── Security ────────────────────────────────────────────────────────────────

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
http_bearer = HTTPBearer(auto_error=False)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire, "iat": datetime.now(timezone.utc)})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(http_bearer),
    db: AsyncSession = Depends(get_db),
) -> User:
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    payload = decode_access_token(credentials.credentials)
    user_id: Optional[int] = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is disabled",
        )
    return user


async def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrator privileges required",
        )
    return current_user


async def get_optional_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(http_bearer),
    db: AsyncSession = Depends(get_db),
) -> Optional[User]:
    if not credentials:
        return None
    try:
        payload = decode_access_token(credentials.credentials)
        user_id = payload.get("sub")
        if not user_id:
            return None
        result = await db.execute(select(User).where(User.id == int(user_id)))
        return result.scalar_one_or_none()
    except HTTPException:
        return None


# ─── Lifespan ────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    logger.info("Starting Yacht Rental API v%s [%s]", APP_VERSION, ENVIRONMENT)
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        logger.info("Database tables initialized successfully")
    except Exception as exc:
        logger.error("Failed to initialize database: %s", exc)
        raise
    yield
    logger.info("Shutting down Yacht Rental API")
    await engine.dispose()
    logger.info("Database connections closed")


# ─── App Factory ─────────────────────────────────────────────────────────────

app = FastAPI(
    title="Yacht Rental API",
    description=(
        "Premium yacht rental service API. "
        "Browse our fleet, make bookings, and manage your account."
    ),
    version=APP_VERSION,
    docs_url=None,
    redoc_url=None,
    openapi_url="/api/openapi.json",
    lifespan=lifespan,
)

# ─── CORS ────────────────────────────────────────────────────────────────────

SUBDOMAIN_REGEX = re.compile(
    r"^https?://"
    r"(localhost"
    r"|(\w[\w\-]*\.)?localhost"
    r"|(\w[\w\-]*\.)?yachtrental\.com"
    r"|(\w[\w\-]*\.)?yachtrental\.io"
    r")$",
    re.IGNORECASE,
)


class RegexCORSMiddleware:
    """CORS middleware supporting regex-based origin matching (all subdomains)."""

    def __init__(self, app, pattern: re.Pattern):
        self.app = app
        self.pattern = pattern

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope.get("headers", []))
            origin = headers.get(b"origin", b"").decode()

            async def send_with_cors(response):
                if response["type"] == "http.response.start":
                    cors_headers = []
                    if origin and self.pattern.match(origin):
                        cors_headers = [
                            (b"access-control-allow-origin", origin.encode()),
                            (b"access-control-allow-credentials", b"true"),
                            (b"access-control-allow-methods", b"GET, POST, PUT, DELETE, OPTIONS, PATCH"),
                            (b"access-control-allow-headers", b"Content-Type, Authorization, X-Requested-With, Accept"),
                            (b"access-control-max-age", b"86400"),
                            (b"vary", b"Origin"),
                        ]
                    response = dict(response)
                    response["headers"] = list(response.get("headers", [])) + cors_headers
                await send(response)

            # Handle preflight
            if scope["method"] == "OPTIONS" if "method" in scope else False:
                from starlette.responses import Response
                resp = Response(status_code=204)
                await resp(scope, receive, send_with_cors)
                return

            await self.app(scope, receive, send_with_cors)
        else:
            await self.app(scope, receive, send)


# Use FastAPI's built-in CORS with regex allow_origin_regex
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https?://(localhost|([\w\-]+\.)?localhost|([\w\-]+\.)?yachtrental\.(com|io))$",
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["Content-Type", "Authorization", "X-Requested-With", "Accept"],
    max_age=86400,
)


# ─── Pydantic Schemas ─────────────────────────────────────────────────────────

class YachtBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=200, examples=["Azure Dream"])
    description: str = Field(..., min_length=10, examples=["Luxury sailing yacht..."])
    yacht_type: str = Field(..., examples=["sailboat", "motor", "catamaran", "superyacht"])
    length_ft: float = Field(..., gt=0, le=1000, examples=[65.5])
    capacity: int = Field(..., gt=0, le=500, examples=[12])
    cabins: int = Field(..., ge=0, le=50, examples=[4])
    price_per_day: float = Field(..., gt=0, examples=[2500.00])
    location: str = Field(..., min_length=2, max_length=200, examples=["Monaco, French Riviera"])
    manufacturer: Optional[str] = Field(None, max_length=100, examples=["Sunseeker"])
    year_built: Optional[int] = Field(None, ge=1900, le=2030, examples=[2022])
    is_available: bool = Field(True)
    amenities: Optional[List[str]] = Field(default_factory=list, examples=[["WiFi", "AC", "Jacuzzi"]])
    images: Optional[List[str]] = Field(default_factory=list, examples=[["https://example.com/yacht1.jpg"]])
    thumbnail: Optional[str] = Field(None, examples=["https://example.com/thumb.jpg"])
    rating: Optional[float] = Field(None, ge=0.0, le=5.0, examples=[4.8])
    review_count: Optional[int] = Field(0, ge=0, examples=[47])


class YachtCreate(YachtBase):
    pass


class YachtUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=200)
    description: Optional[str] = Field(None, min_length=10)
    yacht_type: Optional[str] = None
    length_ft: Optional[float] = Field(None, gt=0, le=1000)
    capacity: Optional[int] = Field(None, gt=0, le=500)
    cabins: Optional[int] = Field(None, ge=0, le=50)
    price_per_day: Optional[float] = Field(None, gt=0)
    location: Optional[str] = Field(None, min_length=2, max_length=200)
    manufacturer: Optional[str] = Field(None, max_length=100)
    year_built: Optional[int] = Field(None, ge=1900, le=2030)
    is_available: Optional[bool] = None
    amenities: Optional[List[str]] = None
    images: Optional[List[str]] = None
    thumbnail: Optional[str] = None
    rating: Optional[float] = Field(None, ge=0.0, le=5.0)
    review_count: Optional[int] = Field(None, ge=0)


class YachtResponse(YachtBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class YachtListResponse(BaseModel):
    items: List[YachtResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class BookingBase(BaseModel):
    yacht_id: int = Field(..., gt=0, examples=[1])
    check_in: datetime = Field(..., examples=["2026-06-15T10:00:00"])
    check_out: datetime = Field(..., examples=["2026-06-22T10:00:00"])
    guests: int = Field(..., gt=0, le=500, examples=[6])
    special_requests: Optional[str] = Field(None, max_length=2000)
    contact_name: str = Field(..., min_length=2, max_length=200, examples=["John Smith"])
    contact_email: EmailStr = Field(..., examples=["john@example.com"])
    contact_phone: Optional[str] = Field(None, max_length=30, examples=["+1 555 123 4567"])

    @field_validator("check_out")
    @classmethod
    def check_out_after_check_in(cls, v, info):
        if "check_in" in info.data and v <= info.data["check_in"]:
            raise ValueError("check_out must be after check_in")
        return v

    @field_validator("check_in")
    @classmethod
    def check_in_future(cls, v):
        if v <= datetime.now(timezone.utc).replace(tzinfo=None):
            raise ValueError("check_in must be in the future")
        return v


class BookingCreate(BookingBase):
    pass


class BookingResponse(BookingBase):
    id: int
    user_id: Optional[int] = None
    status: str
    total_price: Optional[float] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    yacht: Optional[YachtResponse] = None

    model_config = {"from_attributes": True}


class BookingListResponse(BaseModel):
    items: List[BookingResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class ContactRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=200, examples=["Jane Doe"])
    email: EmailStr = Field(..., examples=["jane@example.com"])
    phone: Optional[str] = Field(None, max_length=30, examples=["+44 20 1234 5678"])
    subject: str = Field(..., min_length=3, max_length=300, examples=["Charter Inquiry"])
    message: str = Field(..., min_length=10, max_length=5000, examples=["I'm interested in..."])
    yacht_id: Optional[int] = Field(None, gt=0, examples=[3])


class ContactResponse(BaseModel):
    id: int
    name: str
    email: str
    subject: str
    created_at: datetime
    model_config = {"from_attributes": True}


class UserRegister(BaseModel):
    email: EmailStr = Field(..., examples=["user@example.com"])
    password: str = Field(..., min_length=8, max_length=128, examples=["Str0ng!Pass"])
    full_name: str = Field(..., min_length=2, max_length=200, examples=["John Smith"])
    phone: Optional[str] = Field(None, max_length=30, examples=["+1 555 000 0000"])

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        return v


class UserLogin(BaseModel):
    email: EmailStr = Field(..., examples=["user@example.com"])
    password: str = Field(..., examples=["Str0ng!Pass"])


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    phone: Optional[str] = None
    is_active: bool
    is_admin: bool
    created_at: datetime
    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = ACCESS_TOKEN_EXPIRE_MINUTES * 60
    user: UserResponse


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: datetime
    environment: str
    database: str


# ─── Routers ─────────────────────────────────────────────────────────────────
# We define routes inline on the main app using APIRouter for clean grouping.

from fastapi import APIRouter

yachts_router = APIRouter(prefix="/api/yachts", tags=["Yachts"])
bookings_router = APIRouter(prefix="/api/bookings", tags=["Bookings"])
contact_router = APIRouter(prefix="/api/contact", tags=["Contact"])
auth_router = APIRouter(prefix="/api/auth", tags=["Authentication"])


# ─── Yachts Endpoints ────────────────────────────────────────────────────────

@yachts_router.get("", response_model=YachtListResponse, summary="List all yachts")
async def list_yachts(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(12, ge=1, le=100, description="Items per page"),
    yacht_type: Optional[str] = Query(None, description="Filter by type: sailboat, motor, catamaran, superyacht"),
    location: Optional[str] = Query(None, description="Filter by location (partial match)"),
    min_price: Optional[float] = Query(None, ge=0, description="Minimum price per day"),
    max_price: Optional[float] = Query(None, ge=0, description="Maximum price per day"),
    min_capacity: Optional[int] = Query(None, ge=1, description="Minimum guest capacity"),
    max_capacity: Optional[int] = Query(None, ge=1, description="Maximum guest capacity"),
    min_length: Optional[float] = Query(None, ge=0, description="Minimum length in feet"),
    available_only: bool = Query(True, description="Show only available yachts"),
    search: Optional[str] = Query(None, description="Search name or description"),
    sort_by: str = Query("created_at", description="Sort field: price_per_day, length_ft, rating, created_at"),
    sort_order: str = Query("desc", description="Sort direction: asc or desc"),
    db: AsyncSession = Depends(get_db),
):
    filters = []

    if available_only:
        filters.append(Yacht.is_available == True)
    if yacht_type:
        filters.append(Yacht.yacht_type == yacht_type.lower())
    if location:
        filters.append(Yacht.location.ilike(f"%{location}%"))
    if min_price is not None:
        filters.append(Yacht.price_per_day >= min_price)
    if max_price is not None:
        filters.append(Yacht.price_per_day <= max_price)
    if min_capacity is not None:
        filters.append(Yacht.capacity >= min_capacity)
    if max_capacity is not None:
        filters.append(Yacht.capacity <= max_capacity)
    if min_length is not None:
        filters.append(Yacht.length_ft >= min_length)
    if search:
        filters.append(
            or_(
                Yacht.name.ilike(f"%{search}%"),
                Yacht.description.ilike(f"%{search}%"),
                Yacht.manufacturer.ilike(f"%{search}%"),
            )
        )

    count_query = select(func.count(Yacht.id))
    if filters:
        count_query = count_query.where(and_(*filters))
    total_result = await db.execute(count_query)
    total = total_result.scalar_one()

    # Sorting
    allowed_sort_fields = {
        "price_per_day": Yacht.price_per_day,
        "length_ft": Yacht.length_ft,
        "rating": Yacht.rating,
        "created_at": Yacht.created_at,
        "name": Yacht.name,
        "capacity": Yacht.capacity,
    }
    sort_column = allowed_sort_fields.get(sort_by, Yacht.created_at)
    order_expr = sort_column.desc() if sort_order.lower() == "desc" else sort_column.asc()

    offset = (page - 1) * page_size
    query = select(Yacht).where(and_(*filters)).order_by(order_expr).offset(offset).limit(page_size)
    result = await db.execute(query)
    yachts = result.scalars().all()

    total_pages = max(1, (total + page_size - 1) // page_size)
    return YachtListResponse(
        items=[YachtResponse.model_validate(y) for y in yachts],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@yachts_router.get("/{yacht_id}", response_model=YachtResponse, summary="Get a single yacht")
async def get_yacht(yacht_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Yacht).where(Yacht.id == yacht_id))
    yacht = result.scalar_one_or_none()
    if not yacht:
        raise HTTPException(status_code=404, detail=f"Yacht with id {yacht_id} not found")
    return YachtResponse.model_validate(yacht)


@yachts_router.post("", response_model=YachtResponse, status_code=201, summary="Create a new yacht")
async def create_yacht(
    data: YachtCreate,
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(get_current_admin),
):
    yacht = Yacht(**data.model_dump())
    db.add(yacht)
    await db.commit()
    await db.refresh(yacht)
    logger.info("Yacht created: id=%s name=%s", yacht.id, yacht.name)
    return YachtResponse.model_validate(yacht)


@yachts_router.put("/{yacht_id}", response_model=YachtResponse, summary="Update a yacht")
async def update_yacht(
    yacht_id: int,
    data: YachtUpdate,
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(get_current_admin),
):
    result = await db.execute(select(Yacht).where(Yacht.id == yacht_id))
    yacht = result.scalar_one_or_none()
    if not yacht:
        raise HTTPException(status_code=404, detail=f"Yacht with id {yacht_id} not found")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(yacht, field, value)
    yacht.updated_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(yacht)
    logger.info("Yacht updated: id=%s", yacht_id)
    return YachtResponse.model_validate(yacht)


@yachts_router.delete("/{yacht_id}", status_code=204, summary="Delete a yacht")
async def delete_yacht(
    yacht_id: int,
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(get_current_admin),
):
    result = await db.execute(select(Yacht).where(Yacht.id == yacht_id))
    yacht = result.scalar_one_or_none()
    if not yacht:
        raise HTTPException(status_code=404, detail=f"Yacht with id {yacht_id} not found")
    await db.delete(yacht)
    await db.commit()
    logger.info("Yacht deleted: id=%s", yacht_id)


# ─── Bookings Endpoints ───────────────────────────────────────────────────────

@bookings_router.post("", response_model=BookingResponse, status_code=201, summary="Create a booking")
async def create_booking(
    data: BookingCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    # Verify yacht exists and is available
    yacht_result = await db.execute(select(Yacht).where(Yacht.id == data.yacht_id))
    yacht = yacht_result.scalar_one_or_none()
    if not yacht:
        raise HTTPException(status_code=404, detail=f"Yacht with id {data.yacht_id} not found")
    if not yacht.is_available:
        raise HTTPException(status_code=409, detail="This yacht is not available for booking")

    # Check capacity
    if data.guests > yacht.capacity:
        raise HTTPException(
            status_code=422,
            detail=f"Guest count ({data.guests}) exceeds yacht capacity ({yacht.capacity})",
        )

    # Check for overlapping bookings
    overlap_result = await db.execute(
        select(Booking).where(
            and_(
                Booking.yacht_id == data.yacht_id,
                Booking.status.in_(["confirmed", "pending"]),
                Booking.check_in < data.check_out,
                Booking.check_out > data.check_in,
            )
        )
    )
    if overlap_result.scalar_one_or_none():
        raise HTTPException(
            status_code=409,
            detail="The yacht is already booked for the selected dates",
        )

    # Calculate total price
    delta = data.check_out - data.check_in
    days = max(1, delta.days)
    total_price = round(yacht.price_per_day * days, 2)

    booking = Booking(
        **data.model_dump(),
        user_id=current_user.id if current_user else None,
        status="pending",
        total_price=total_price,
    )
    db.add(booking)
    await db.commit()
    await db.refresh(booking)

    # Eagerly load yacht for response
    await db.refresh(booking, attribute_names=["yacht"])

    logger.info(
        "Booking created: id=%s yacht_id=%s email=%s total=%.2f",
        booking.id, booking.yacht_id, booking.contact_email, total_price,
    )
    return BookingResponse.model_validate(booking)


@bookings_router.get("", response_model=BookingListResponse, summary="List bookings")
async def list_bookings(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status_filter: Optional[str] = Query(None, alias="status", description="pending, confirmed, cancelled, completed"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    filters = []
    if not current_user.is_admin:
        filters.append(Booking.user_id == current_user.id)
    if status_filter:
        filters.append(Booking.status == status_filter)

    count_q = select(func.count(Booking.id))
    if filters:
        count_q = count_q.where(and_(*filters))
    total = (await db.execute(count_q)).scalar_one()

    offset = (page - 1) * page_size
    q = (
        select(Booking)
        .where(and_(*filters))
        .order_by(Booking.created_at.desc())
        .offset(offset)
        .limit(page_size)
    )
    result = await db.execute(q)
    bookings = result.scalars().all()

    # Load yacht relationships
    for b in bookings:
        await db.refresh(b, attribute_names=["yacht"])

    total_pages = max(1, (total + page_size - 1) // page_size)
    return BookingListResponse(
        items=[BookingResponse.model_validate(b) for b in bookings],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@bookings_router.get("/{booking_id}", response_model=BookingResponse, summary="Get a booking")
async def get_booking(
    booking_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Booking).where(Booking.id == booking_id))
    booking = result.scalar_one_or_none()
    if not booking:
        raise HTTPException(status_code=404, detail=f"Booking {booking_id} not found")

    if not current_user.is_admin and booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied to this booking")

    await db.refresh(booking, attribute_names=["yacht"])
    return BookingResponse.model_validate(booking)


@bookings_router.patch("/{booking_id}/cancel", response_model=BookingResponse, summary="Cancel a booking")
async def cancel_booking(
    booking_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Booking).where(Booking.id == booking_id))
    booking = result.scalar_one_or_none()
    if not booking:
        raise HTTPException(status_code=404, detail=f"Booking {booking_id} not found")

    if not current_user.is_admin and booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied to this booking")

    if booking.status in ("cancelled", "completed"):
        raise HTTPException(
            status_code=409,
            detail=f"Booking cannot be cancelled (current status: {booking.status})",
        )

    booking.status = "cancelled"
    booking.updated_at = datetime.now(timezone.utc)
    await db.commit()
    await db.refresh(booking, attribute_names=["yacht"])
    logger.info("Booking cancelled: id=%s", booking_id)
    return BookingResponse.model_validate(booking)


# ─── Contact Endpoints ────────────────────────────────────────────────────────

@contact_router.post("", response_model=ContactResponse, status_code=201, summary="Send a contact message")
async def create_contact_message(
    data: ContactRequest,
    db: AsyncSession = Depends(get_db),
):
    # If yacht_id provided, verify it exists
    if data.yacht_id:
        yacht_result = await db.execute(select(Yacht).where(Yacht.id == data.yacht_id))
        if not yacht_result.scalar_one_or_none():
            raise HTTPException(status_code=404, detail=f"Yacht {data.yacht_id} not found")

    message = ContactMessage(**data.model_dump())
    db.add(message)
    await db.commit()
    await db.refresh(message)
    logger.info(
        "Contact message received: id=%s from=%s subject=%s",
        message.id, message.email, message.subject,
    )
    return ContactResponse.model_validate(message)


# ─── Auth Endpoints ───────────────────────────────────────────────────────────

@auth_router.post("/register", response_model=TokenResponse, status_code=201, summary="Register a new user")
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(User).where(User.email == data.email.lower()))
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=409,
            detail="An account with this email already exists",
        )

    user = User(
        email=data.email.lower(),
        hashed_password=hash_password(data.password),
        full_name=data.full_name,
        phone=data.phone,
        is_active=True,
        is_admin=False,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    token = create_access_token({"sub": str(user.id), "email": user.email})
    logger.info("User registered: id=%s email=%s", user.id, user.email)
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user),
    )


@auth_router.post("/login", response_model=TokenResponse, summary="Login and receive JWT")
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == data.email.lower()))
    user = result.scalar_one_or_none()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is disabled")

    token = create_access_token({"sub": str(user.id), "email": user.email})
    logger.info("User logged in: id=%s email=%s", user.id, user.email)
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user),
    )


@auth_router.get("/me", response_model=UserResponse, summary="Get current user profile")
async def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)


# ─── Health Endpoint ──────────────────────────────────────────────────────────

@app.get("/health", response_model=HealthResponse, tags=["Health"], summary="Health check")
async def health_check(db: AsyncSession = Depends(get_db)):
    db_status = "healthy"
    try:
        await db.execute(select(1))
    except Exception as exc:
        logger.warning("Database health check failed: %s", exc)
        db_status = "unhealthy"

    return HealthResponse(
        status="ok" if db_status == "healthy" else "degraded",
        version=APP_VERSION,
        timestamp=datetime.now(timezone.utc),
        environment=ENVIRONMENT,
        database=db_status,
    )


# ─── Custom OpenAPI Docs ──────────────────────────────────────────────────────

@app.get("/api/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url="/api/openapi.json",
        title="Yacht Rental API Docs",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        swagger_favicon_url="https://fastapi.tiangolo.com/img/favicon.png",
    )


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    schema["info"]["x-logo"] = {"url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png"}
    schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Enter your JWT token obtained from /api/auth/login",
        }
    }
    # Apply security globally
    for path_data in schema.get("paths", {}).values():
        for operation in path_data.values():
            if isinstance(operation, dict):
                operation.setdefault("security", [{"BearerAuth": []}])
    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi


# ─── Exception Handlers ───────────────────────────────────────────────────────

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    logger.warning(
        "HTTP %s %s %s: %s",
        exc.status_code, request.method, request.url.path, exc.detail,
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "status_code": exc.status_code,
            "detail": exc.detail,
            "path": str(request.url.path),
        },
        headers=getattr(exc, "headers", None),
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("Unhandled exception on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "status_code": 500,
            "detail": "An internal server error occurred. Please try again later.",
            "path": str(request.url.path),
        },
    )


# ─── Register Routers ─────────────────────────────────────────────────────────

app.include_router(yachts_router)
app.include_router(bookings_router)
app.include_router(contact_router)
app.include_router(auth_router)


# ─── Root Redirect ────────────────────────────────────────────────────────────

@app.get("/", include_in_schema=False)
async def root():
    return JSONResponse(
        content={
            "service": "Yacht Rental API",
            "version": APP_VERSION,
            "docs": "/api/docs",
            "health": "/health",
        }
    )