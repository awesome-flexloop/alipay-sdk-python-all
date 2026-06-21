#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecifiedDeductRuleParams(AlipayModel):
    specified_pay_amount: Optional[str] = None
    specified_pay_trigger_amount: Optional[str] = None
    specified_pay_trigger_unit: Optional[str] = None
