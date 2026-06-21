#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VcpCalcRule import VcpCalcRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcpDiscountInfo(AlipayModel):
    calc_rules: Optional[List[VcpCalcRule]] = None
    calc_type_mode: Optional[str] = None
    ceiling_amount: Optional[str] = None
    ceiling_count: Optional[str] = None
    discount_type: Optional[str] = None
