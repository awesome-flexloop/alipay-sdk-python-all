#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardDiscountRecoverRule(AlipayModel):
    least_period: Optional[str] = None
    recover_rule: Optional[str] = None
