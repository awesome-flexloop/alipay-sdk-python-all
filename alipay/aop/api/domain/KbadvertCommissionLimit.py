#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbadvertCommissionLimit(AlipayModel):
    commission_user_type: Optional[str] = None
    level: Optional[str] = None
    max_max_amount: Optional[str] = None
    max_quota_amount: Optional[str] = None
    min_commission_percentage: Optional[str] = None
    min_quota_amount: Optional[str] = None
