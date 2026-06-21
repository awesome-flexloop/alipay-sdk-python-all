#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvailableTimeInfo(AlipayModel):
    available_days: Optional[str] = None
    from_time: Optional[str] = None
    limit_period_unit: Optional[str] = None
    to_time: Optional[str] = None
