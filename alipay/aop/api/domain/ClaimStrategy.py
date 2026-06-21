#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClaimStrategy(AlipayModel):
    accident_type: Optional[str] = None
    biz_data: Optional[str] = None
    constant: Optional[str] = None
    end_section: Optional[str] = None
    max_amount: Optional[str] = None
    min_amount: Optional[str] = None
    price_ratio: Optional[str] = None
    start_compensation_time: Optional[str] = None
    start_section: Optional[str] = None
    time_ratio: Optional[str] = None
