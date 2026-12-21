from pydantic import BaseModel, computed_field, field_validator
from typing import Optional
from datetime import datetime

_ALLOWED_PRIORITIES = {"low", "medium", "high"}


class ReminderCreate(BaseModel):
    title: str
    description: Optional[str] = None
    due_time: datetime
    priority: str = "medium"

    @field_validator("priority")
    @classmethod
    def _validate_priority(cls, v: str) -> str:
        clean = (v or "medium").strip().lower()
        return clean if clean in _ALLOWED_PRIORITIES else "medium"


class ReminderUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_time: Optional[datetime] = None
    status: Optional[str] = None
    is_completed: Optional[bool] = None
    priority: Optional[str] = None
    snooze_minutes: Optional[int] = None

    @field_validator("priority")
    @classmethod
    def _validate_priority(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        clean = v.strip().lower()
        return clean if clean in _ALLOWED_PRIORITIES else "medium"


class ReminderResponse(BaseModel):
    id: int
    employee_id: int
    title: str
    description: Optional[str]
    due_time: datetime
    status: str
    priority: str = "medium"
    snooze_count: int
    created_at: datetime
    updated_at: datetime

    @computed_field
    @property
    def is_completed(self) -> bool:
        return (self.status or "").lower() == "completed"

    class Config:
        from_attributes = True
