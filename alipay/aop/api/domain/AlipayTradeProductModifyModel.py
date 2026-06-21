#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeProductModifyModel(AlipayModel):
    default_price_id: Optional[str] = None
    description: Optional[str] = None
    metadata: Optional[str] = None
    name: Optional[str] = None
    product_id: Optional[str] = None
