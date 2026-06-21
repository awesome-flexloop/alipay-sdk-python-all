#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleOdItem import ScheduleOdItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleOdResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[ScheduleOdItem]] = None
    message: Optional[str] = None
