#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OverdueDetail(AlipayModel):
    overdue_day: Optional[str] = None
    overdue_desc: Optional[str] = None
    overdue_fee: Optional[str] = None
    overdue_period_num: Optional[str] = None
    overdue_time: Optional[str] = None
