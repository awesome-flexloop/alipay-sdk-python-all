#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CanNoUseLimitDayInfo import CanNoUseLimitDayInfo
from alipay.aop.api.domain.LimitDayInfo import LimitDayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UseDuration(AlipayModel):
    can_no_use_date_list: Optional[List[CanNoUseLimitDayInfo]] = None
    can_use_date_list: Optional[List[LimitDayInfo]] = None
    use_time_type: Optional[str] = None
