#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmokingHistory(AlipayModel):
    daily_smoking: Optional[str] = None
    daily_smoking_unit: Optional[str] = None
    last_smoking: Optional[str] = None
    smoking_cessation: Optional[str] = None
    smoking_time: Optional[str] = None
    smoking_time_unit: Optional[str] = None
