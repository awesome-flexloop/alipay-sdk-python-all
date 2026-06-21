#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSubOrderInspectProductVO(AlipayModel):
    inspect_price: Optional[str] = None
    product_code: Optional[str] = None
    product_unique_id: Optional[str] = None
    real_unit_pricing: Optional[str] = None
