#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScheduleWorkItems import ScheduleWorkItems
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleWorkResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[ScheduleWorkItems] = None
    message: Optional[str] = None
