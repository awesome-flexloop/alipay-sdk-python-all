#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnitedCountInfo(AlipayModel):
    max_day_count: Optional[str] = None
    max_life_count: Optional[str] = None
    max_month_count: Optional[str] = None
    max_week_count: Optional[str] = None
    remain_day_count: Optional[str] = None
    remain_life_count: Optional[str] = None
    remain_month_count: Optional[str] = None
    remain_week_count: Optional[str] = None
