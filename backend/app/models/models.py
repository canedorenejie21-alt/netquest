
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# ==========================================
# 1. USERS
# ==========================================

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# ==========================================
# 2. TOPOLOGIES
# ==========================================

class Topology(Base):
    __tablename__ = "topologies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )


# ==========================================
# 3. NETWORK DEVICES
# ==========================================

class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    topology_id: Mapped[int] = mapped_column(ForeignKey("topologies.id"))

    device_type: Mapped[str] = mapped_column(String(50))
    label: Mapped[str] = mapped_column(String(100))

    ip_address: Mapped[str | None] = mapped_column(
        String(45), nullable=True
    )

    x: Mapped[float] = mapped_column(default=0)
    y: Mapped[float] = mapped_column(default=0)

    configuration: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )


# ==========================================
# 4. NETWORK CONNECTIONS
# ==========================================

class Connection(Base):
    __tablename__ = "connections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    topology_id: Mapped[int] = mapped_column(ForeignKey("topologies.id"))

    source_device_id: Mapped[int] = mapped_column(ForeignKey("devices.id"))
    target_device_id: Mapped[int] = mapped_column(ForeignKey("devices.id"))

    connection_type: Mapped[str] = mapped_column(
        String(50), default="ethernet"
    )


# ==========================================
# 5. MISSIONS
# ==========================================

class Mission(Base):
    __tablename__ = "missions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(Text)

    category: Mapped[str] = mapped_column(String(100))
    difficulty: Mapped[str] = mapped_column(String(50))

    xp_reward: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


# ==========================================
# 6. USER MISSION PROGRESS
# ==========================================

class UserMission(Base):
    __tablename__ = "user_missions"

    __table_args__ = (
        UniqueConstraint(
            "user_id", "mission_id",
            name="uq_user_mission"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    mission_id: Mapped[int] = mapped_column(ForeignKey("missions.id"))

    status: Mapped[str] = mapped_column(
        String(30), default="not_started"
    )

    score: Mapped[int] = mapped_column(Integer, default=0)

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )


# ==========================================
# 7. XP TRANSACTIONS
# ==========================================

class XPTransaction(Base):
    __tablename__ = "xp_transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    amount: Mapped[int] = mapped_column(Integer)
    reason: Mapped[str] = mapped_column(String(255))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# ==========================================
# 8. USER PROGRESS
# ==========================================

class UserProgress(Base):
    __tablename__ = "user_progress"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), unique=True
    )

    total_xp: Mapped[int] = mapped_column(Integer, default=0)
    level: Mapped[int] = mapped_column(Integer, default=1)

    completed_missions: Mapped[int] = mapped_column(Integer, default=0)

    missions_state: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    topology_state: Mapped[dict | None] = mapped_column(JSON, nullable=True)
