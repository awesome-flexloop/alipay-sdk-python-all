#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentAbilityPostbackResponse(AlipayModel):
    error_order: Optional[str] = None
    order_ids: Optional[str] = None
