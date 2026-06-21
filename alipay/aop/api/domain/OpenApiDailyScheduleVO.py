#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiDailyScheduleVO(AlipayModel):
    daily_schedule_id: Optional[str] = None
    date: Optional[str] = None
    name: Optional[str] = None
    over_limit: Optional[str] = None
    step_list: Optional[str] = None
