#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinancialHolidayDayDTO(AlipayModel):
    day: Optional[str] = None
    day_of_week: Optional[str] = None
    day_type: Optional[str] = None
    event_name: Optional[str] = None
    gmt_modified: Optional[str] = None
    month: Optional[str] = None
    year: Optional[str] = None
