#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishTimeRangeInfo import KbdishTimeRangeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishPeriodExtendInfo(AlipayModel):
    end_date: Optional[str] = None
    start_date: Optional[str] = None
    time_range_list: Optional[List[KbdishTimeRangeInfo]] = None
    weeks: Optional[str] = None
