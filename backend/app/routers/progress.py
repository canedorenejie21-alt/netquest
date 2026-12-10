from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional

from app.database import SessionLocal
from app.models import User, UserProgress
from app.routers.auth import get_current_user, get_db

router = APIRouter(prefix="/api/progress", tags=["Progress"])


class ProgressPayload(BaseModel):
    username: Optional[str] = None
    xp: int = 0
    level: int = 1
    completed_missions: List[str] = Field(default_factory=list)
    missions: List[Dict[str, Any]] = Field(default_factory=list)
    devices: List[Dict[str, Any]] = Field(default_factory=list)
    connections: List[Dict[str, Any]] = Field(default_factory=list)


class ProgressResponse(BaseModel):
    username: str
    xp: int
    level: int
    completed_missions: List[str]
    missions: List[Dict[str, Any]]
    devices: List[Dict[str, Any]]
    connections: List[Dict[str, Any]]


@router.get("", response_model=ProgressResponse)
def load_progress(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    progress = db.query(UserProgress).filter(UserProgress.user_id == current_user.id).first()
    if not progress:
        progress = UserProgress(user_id=current_user.id)
        db.add(progress)
        db.commit()
        db.refresh(progress)
    return ProgressResponse(
        username=current_user.username,
        xp=progress.total_xp or 0,
        level=progress.level or 1,
        completed_missions=progress.missions_state.get("completed", []) if progress.missions_state else [],
        missions=progress.missions_state.get("missions", []) if progress.missions_state else [],
        devices=progress.topology_state.get("devices", []) if progress.topology_state else [],
        connections=progress.topology_state.get("connections", []) if progress.topology_state else [],
    )


@router.put("", response_model=ProgressResponse)
def save_progress(payload: ProgressPayload, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    progress = db.query(UserProgress).filter(UserProgress.user_id == current_user.id).first()
    if not progress:
        progress = UserProgress(user_id=current_user.id)
        db.add(progress)

    progress.total_xp = payload.xp
    progress.level = payload.level
    progress.missions_state = {
        "completed": payload.completed_missions,
        "missions": payload.missions,
    }
    progress.topology_state = {
        "devices": payload.devices,
        "connections": payload.connections,
    }
    if payload.username:
        current_user.username = payload.username
    db.commit()
    db.refresh(progress)
    return ProgressResponse(
        username=current_user.username,
        xp=progress.total_xp or 0,
        level=progress.level or 1,
        completed_missions=payload.completed_missions,
        missions=payload.missions,
        devices=payload.devices,
        connections=payload.connections,
    )


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
def reset_progress(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    progress = db.query(UserProgress).filter(UserProgress.user_id == current_user.id).first()
    if progress:
        progress.total_xp = 0
        progress.level = 1
        progress.missions_state = {"completed": [], "missions": []}
        progress.topology_state = {"devices": [], "connections": []}
        db.commit()
    return None