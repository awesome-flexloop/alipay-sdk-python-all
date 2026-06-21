#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiDailyScheduleVO import OpenApiDailyScheduleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserScheduleVO(AlipayModel):
    over_limit: Optional[str] = None
    schedule_content: Optional[List[OpenApiDailyScheduleVO]] = None
    schedule_id: Optional[str] = None
