#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CycleAvgDiscountAmountConfig import CycleAvgDiscountAmountConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankPreferenceIntelligentRule(AlipayModel):
    avg_discount_amount: Optional[str] = None
    avg_discount_amount_type: Optional[str] = None
    cycle_avg_discount_amount_config_list: Optional[List[CycleAvgDiscountAmountConfig]] = None
    max_amount: Optional[str] = None
    min_amount: Optional[str] = None
    optimization_target: Optional[str] = None
