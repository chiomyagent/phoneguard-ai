from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    SAFE = "SAFE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class AppProfile(BaseModel):
    app_name: str
    package_name: str | None = None
    category: str = "unknown"
    source: str = "unknown"  # play_store, unknown_source, vendor_store, preinstalled
    permissions: list[str] = Field(default_factory=list)
    special_access: list[str] = Field(default_factory=list)
    notes: str | None = None


class Finding(BaseModel):
    title: str
    severity: RiskLevel
    points: int
    explanation: str
    evidence: list[str] = Field(default_factory=list)


class AuditReport(BaseModel):
    app: AppProfile
    risk_score: int
    risk_level: RiskLevel
    findings: list[Finding]
    recommended_actions: list[str]
    mimo_summary: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)
