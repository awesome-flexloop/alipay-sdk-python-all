#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentMethod(AlipayModel):
    customer_id: Optional[str] = None
    open_id: Optional[str] = None
    payment_method_type: Optional[str] = None
