#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentFactor(AlipayModel):
    is_cashier_payment: Optional[str] = None
    is_in_store_payment: Optional[str] = None
