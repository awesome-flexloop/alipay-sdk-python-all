#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseQuotaInfo(AlipayModel):
    currency: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    freeze: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    quota_available: Optional[str] = None
    quota_id: Optional[str] = None
    quota_locked: Optional[str] = None
    quota_total: Optional[str] = None
    quota_type: Optional[str] = None
    quota_used: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
