#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomerDefineDeductRule import CustomerDefineDeductRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductInfo(AlipayModel):
    customer_define_deduct_rule: Optional[CustomerDefineDeductRule] = None
