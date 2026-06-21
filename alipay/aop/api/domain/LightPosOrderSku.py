#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LightPosOrderSku(AlipayModel):
    amount: Optional[str] = None
    name: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
