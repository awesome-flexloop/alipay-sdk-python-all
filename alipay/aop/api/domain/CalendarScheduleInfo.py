#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleInfo import ScheduleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CalendarScheduleInfo(AlipayModel):
    duration: Optional[str] = None
    schedule: Optional[List[ScheduleInfo]] = None
    unit: Optional[str] = None
