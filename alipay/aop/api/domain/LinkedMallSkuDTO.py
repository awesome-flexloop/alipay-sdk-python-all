#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuSpec import SkuSpec
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallSkuDTO(AlipayModel):
    barcode: Optional[str] = None
    can_sell: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    mark_price: Optional[str] = None
    pic_url: Optional[str] = None
    platform_price: Optional[str] = None
    price: Optional[str] = None
    product_id: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
    sku_specs: Optional[List[SkuSpec]] = None
    sku_specs_code: Optional[str] = None
    sku_status: Optional[str] = None
    title: Optional[str] = None
