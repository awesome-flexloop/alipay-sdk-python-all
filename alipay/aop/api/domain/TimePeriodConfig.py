#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimePeriod import TimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimePeriodConfig(AlipayModel):
    time_period_list: Optional[List[TimePeriod]] = None
    week: Optional[str] = None
