#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DateRangeInfo import DateRangeInfo
from alipay.aop.api.domain.TimeRangeInfo import TimeRangeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DateRuleInfo(AlipayModel):
    date_range_info: Optional[DateRangeInfo] = None
    time_range_info: Optional[TimeRangeInfo] = None
