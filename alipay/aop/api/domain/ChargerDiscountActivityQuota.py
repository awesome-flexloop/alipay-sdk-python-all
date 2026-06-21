#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargerDiscountActivityQuota(AlipayModel):
    period_type: Optional[str] = None
    remaining_count: Optional[str] = None
    total_count: Optional[str] = None
    used_count: Optional[str] = None
