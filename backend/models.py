import enum
from datetime import datetime, date
from typing import Any

from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    Date,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class UserRole(str, enum.Enum):
    admin = "admin"
    staff = "staff"
    customer = "customer"


class BookingStatus(str, enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"
    refunded = "refunded"


class InquiryType(str, enum.Enum):
    general = "general"
    booking = "booking"
    charter = "charter"
    corporate = "corporate"
    other = "other"


class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(
        Enum(UserRole, name="user_role_enum"),
        nullable=False,
        default=UserRole.customer,
        server_default=UserRole.customer.value,
    )
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    bookings = relationship("Booking", back_populates="user", lazy="select")

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email} role={self.role}>"


class Yacht(Base):
    __tablename__ = "yachts"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, nullable=False, index=True)
    type = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    capacity = Column(Integer, nullable=False, default=1)
    length_ft = Column(Float, nullable=False, default=0.0)
    year_built = Column(Integer, nullable=True)
    price_per_day = Column(Numeric(12, 2), nullable=False, default=0)
    location = Column(String(255), nullable=True)
    images = Column(JSON, nullable=False, default=list)
    amenities = Column(JSON, nullable=False, default=list)
    specs = Column(JSON, nullable=False, default=dict)
    rating = Column(Float, nullable=False, default=0.0)
    review_count = Column(Integer, nullable=False, default=0)
    featured = Column(Boolean, nullable=False, default=False, server_default="false")
    active = Column(Boolean, nullable=False, default=True, server_default="true")

    bookings = relationship("Booking", back_populates="yacht", lazy="select")

    def __repr__(self) -> str:
        return f"<Yacht id={self.id} name={self.name} slug={self.slug}>"


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    yacht_id = Column(
        BigInteger,
        ForeignKey("yachts.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    user_id = Column(
        BigInteger,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    guests = Column(Integer, nullable=False, default=1)
    total_price = Column(Numeric(14, 2), nullable=False, default=0)
    status = Column(
        Enum(BookingStatus, name="booking_status_enum"),
        nullable=False,
        default=BookingStatus.pending,
        server_default=BookingStatus.pending.value,
        index=True,
    )
    special_requests = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    yacht = relationship("Yacht", back_populates="bookings", lazy="select")
    user = relationship("User", back_populates="bookings", lazy="select")

    def __repr__(self) -> str:
        return (
            f"<Booking id={self.id} yacht_id={self.yacht_id} "
            f"status={self.status} start={self.start_date} end={self.end_date}>"
        )


class ContactInquiry(Base):
    __tablename__ = "contact_inquiries"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, index=True)
    phone = Column(String(50), nullable=True)
    inquiry_type = Column(
        Enum(InquiryType, name="inquiry_type_enum"),
        nullable=False,
        default=InquiryType.general,
        server_default=InquiryType.general.value,
        index=True,
    )
    message = Column(Text, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    def __repr__(self) -> str:
        return (
            f"<ContactInquiry id={self.id} name={self.name} "
            f"email={self.email} type={self.inquiry_type}>"
        )