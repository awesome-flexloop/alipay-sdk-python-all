#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ComplexBusinessTimePeriod import ComplexBusinessTimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComplexBusinessTime(AlipayModel):
    time_period: Optional[List[ComplexBusinessTimePeriod]] = None
    week_day: Optional[str] = None
