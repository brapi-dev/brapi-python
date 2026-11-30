# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["UserUsageResponse", "Usage", "UsageSubscriptionPeriod", "UsageUsageWindow", "UsageTrial"]


class UsageSubscriptionPeriod(BaseModel):
    end: Optional[datetime] = None

    start: Optional[datetime] = None


class UsageUsageWindow(BaseModel):
    available_at: Optional[datetime] = FieldInfo(alias="availableAt", default=None)
    """Quando uma cota esgotada volta a aceitar requisições. `null` abaixo do limite."""

    end: datetime

    start: datetime

    type: Literal["billing-cycle", "rolling-30d"]


class UsageTrial(BaseModel):
    """Requisições de teste do plano Pro. Só aparece no plano gratuito e não renova."""

    limit: int

    remaining: int

    used: int


class Usage(BaseModel):
    current_usage: int = FieldInfo(alias="currentUsage")

    plan_limit: int = FieldInfo(alias="planLimit")

    plan_name: Literal["free", "startup", "pro", "business"] = FieldInfo(alias="planName")

    remaining_usage: int = FieldInfo(alias="remainingUsage")

    subscription_period: UsageSubscriptionPeriod = FieldInfo(alias="subscriptionPeriod")

    usage_window: UsageUsageWindow = FieldInfo(alias="usageWindow")

    trial: Optional[UsageTrial] = None
    """Requisições de teste do plano Pro. Só aparece no plano gratuito e não renova."""


class UserUsageResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    took: int
    """Tempo de processamento, em milissegundos."""

    usage: Usage
