#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantEffectQueryResult(AlipayModel):
    accumulative_recharge_nums: Optional[str] = None
    accumulative_total_allowance: Optional[str] = None
    accumulative_total_days: Optional[str] = None
    accumulative_total_income: Optional[str] = None
    average_recharge_allowance_rate: Optional[str] = None
    date: Optional[str] = None
    effective_increased_income: Optional[str] = None
    increased_income: Optional[str] = None
    merchant_allowance: Optional[str] = None
    merchant_income: Optional[str] = None
    use_rate: Optional[str] = None
