#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FullDiscountDTO(AlipayModel):
    discount: Optional[str] = None
    full_discount_only: Optional[str] = None
    full_discount_sku_id: Optional[str] = None
    min_consumption: Optional[str] = None
    min_nums: Optional[str] = None
    promotion_sku_id: Optional[str] = None
