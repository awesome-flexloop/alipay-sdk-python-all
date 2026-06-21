#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScheduleConfigItem import ScheduleConfigItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleConfigGetResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[ScheduleConfigItem] = None
    message: Optional[str] = None
