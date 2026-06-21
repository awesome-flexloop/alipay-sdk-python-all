#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvailablePeriodInfo(AlipayModel):
    available_week_days: Optional[str] = None
    time_end: Optional[str] = None
    time_start: Optional[str] = None
