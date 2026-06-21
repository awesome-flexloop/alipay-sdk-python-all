#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskpluscoreRiskQueryOrderInfo(AlipayModel):
    order_items_name: Optional[str] = None
    order_items_price: Optional[str] = None
    order_items_quantity: Optional[str] = None
