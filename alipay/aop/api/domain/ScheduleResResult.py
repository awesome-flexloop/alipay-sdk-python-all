#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScheduleResItem import ScheduleResItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleResResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[ScheduleResItem] = None
    message: Optional[str] = None
