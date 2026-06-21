#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgWeatherWeeklyStats(AlipayModel):
    acc_precipitation: Optional[str] = None
    acc_temperature: Optional[str] = None
    create_date: Optional[str] = None
    update_date: Optional[str] = None
