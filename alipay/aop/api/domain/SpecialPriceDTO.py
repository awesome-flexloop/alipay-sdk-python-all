#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecialPriceDTO(AlipayModel):
    min_nums: Optional[str] = None
    promotion_sku_id: Optional[str] = None
    special_price: Optional[str] = None
    special_price_only: Optional[str] = None
    special_price_sku_id: Optional[str] = None
