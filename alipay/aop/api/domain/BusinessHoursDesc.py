#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessHoursDesc(AlipayModel):
    days_in_week: Optional[str] = None
    hours: Optional[str] = None
