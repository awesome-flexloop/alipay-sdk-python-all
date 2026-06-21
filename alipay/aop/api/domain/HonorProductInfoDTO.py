#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorProductInfoDTO(AlipayModel):
    apr: Optional[str] = None
    day_rate: Optional[str] = None
    early_repay: Optional[str] = None
    fee_rate: Optional[str] = None
    repay_method: Optional[str] = None
    temp_apr: Optional[str] = None
    temp_day_rate: Optional[str] = None
    temp_price_due_time: Optional[str] = None
    term_nums: Optional[str] = None
