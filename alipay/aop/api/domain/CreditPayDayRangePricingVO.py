#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayDayRangePricingVO(AlipayModel):
    end_date: Optional[str] = None
    int_rate: Optional[str] = None
    interest: Optional[str] = None
    start_date: Optional[str] = None
