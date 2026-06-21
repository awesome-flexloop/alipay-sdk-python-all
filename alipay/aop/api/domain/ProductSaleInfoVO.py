#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuSaleInfoVO import SkuSaleInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductSaleInfoVO(AlipayModel):
    can_sell: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    product_id: Optional[str] = None
    product_status: Optional[str] = None
    quantity: Optional[str] = None
    shop_id: Optional[str] = None
    skus: Optional[List[SkuSaleInfoVO]] = None
    title: Optional[str] = None
