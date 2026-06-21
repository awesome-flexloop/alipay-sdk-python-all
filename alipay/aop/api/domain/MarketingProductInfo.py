#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingProductInfo(AlipayModel):
    assess_amount: Optional[str] = None
    assess_max_amount: Optional[str] = None
    assess_max_quantity: Optional[str] = None
    assess_min_amount: Optional[str] = None
    assess_min_quantity: Optional[str] = None
    assess_quantity: Optional[str] = None
    assess_type: Optional[str] = None
    inspect_amount: Optional[str] = None
    inspect_quantity: Optional[str] = None
    product_category_code: Optional[str] = None
    unit_type: Optional[str] = None
