#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleWorkItem import ScheduleWorkItem
from alipay.aop.api.domain.ScheduleWorkStatItem import ScheduleWorkStatItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleWorkItems(AlipayModel):
    stats: Optional[List[ScheduleWorkStatItem]] = None
    work: Optional[List[ScheduleWorkItem]] = None
