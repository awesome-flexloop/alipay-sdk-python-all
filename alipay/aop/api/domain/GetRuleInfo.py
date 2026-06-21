#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PeriodInfo import PeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GetRuleInfo(AlipayModel):
    end_time: Optional[str] = None
    get_count_limit: Optional[PeriodInfo] = None
    start_time: Optional[str] = None
