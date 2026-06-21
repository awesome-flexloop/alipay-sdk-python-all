#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleListItem import ScheduleListItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleListResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[ScheduleListItem]] = None
    message: Optional[str] = None
