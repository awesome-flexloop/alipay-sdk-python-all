#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleShiftItem import ScheduleShiftItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleShiftResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[ScheduleShiftItem]] = None
    message: Optional[str] = None
