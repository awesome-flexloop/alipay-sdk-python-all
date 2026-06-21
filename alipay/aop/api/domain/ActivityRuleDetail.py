#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityRuleDetail(AlipayModel):
    rule_amount: Optional[str] = None
    rule_discount: Optional[str] = None
    rule_period: Optional[str] = None
    rule_period_unit: Optional[str] = None
    rule_times: Optional[str] = None
