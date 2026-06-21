#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CustomInfo import CustomInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentBusinessInfo(AlipayModel):
    discounts: Optional[List[CustomInfo]] = None
    other: Optional[List[CustomInfo]] = None
    payments: Optional[List[CustomInfo]] = None
