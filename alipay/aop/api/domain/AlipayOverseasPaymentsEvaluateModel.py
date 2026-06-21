#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentFactor import PaymentFactor
from alipay.aop.api.domain.PaymentMethod import PaymentMethod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasPaymentsEvaluateModel(AlipayModel):
    payment_factor: Optional[PaymentFactor] = None
    payment_method: Optional[PaymentMethod] = None
    total_amount: Optional[str] = None
