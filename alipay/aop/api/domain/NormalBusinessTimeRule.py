#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimeRange import TimeRange
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NormalBusinessTimeRule(AlipayModel):
    month: Optional[str] = None
    open_time_list: Optional[List[TimeRange]] = None
    week: Optional[str] = None
