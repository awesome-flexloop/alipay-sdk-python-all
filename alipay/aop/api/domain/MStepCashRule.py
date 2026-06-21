#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MStepCashRule(AlipayModel):
    reduction_amount: Optional[str] = None
    threshold_amount: Optional[str] = None
