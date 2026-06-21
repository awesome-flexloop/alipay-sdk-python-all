#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GolGoodsExtParam(AlipayModel):
    brand_name: Optional[str] = None
    description: Optional[str] = None
    discount_content: Optional[str] = None
    is_tax_free: Optional[str] = None
    specifications: Optional[str] = None
    stock_status: Optional[str] = None
    tax_rate: Optional[str] = None
