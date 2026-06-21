#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessHourItem import BusinessHourItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessHour(AlipayModel):
    end_date: Optional[str] = None
    hour_items: Optional[List[BusinessHourItem]] = None
    start_date: Optional[str] = None
