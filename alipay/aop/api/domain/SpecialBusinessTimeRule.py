#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimeRange import TimeRange
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecialBusinessTimeRule(AlipayModel):
    begin_date: Optional[str] = None
    close_all_day: Optional[str] = None
    end_date: Optional[str] = None
    open_all_day: Optional[str] = None
    open_time_list: Optional[List[TimeRange]] = None
