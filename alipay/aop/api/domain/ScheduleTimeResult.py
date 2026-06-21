#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleTimeItem import ScheduleTimeItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleTimeResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[ScheduleTimeItem]] = None
    message: Optional[str] = None
