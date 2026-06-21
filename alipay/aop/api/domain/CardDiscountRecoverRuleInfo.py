#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardDiscountRecoverRuleInfo(AlipayModel):
    industry_solution_type: Optional[str] = None
    least_period: Optional[str] = None
    recover_rule: Optional[str] = None
