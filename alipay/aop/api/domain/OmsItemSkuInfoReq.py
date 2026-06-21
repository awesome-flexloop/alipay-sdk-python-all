#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OmsItemSkuInfoReq(AlipayModel):
    price: Optional[str] = None
    shelf_code: Optional[str] = None
    sku_code: Optional[str] = None
    sku_id: Optional[str] = None
    spec: Optional[str] = None
    status: Optional[str] = None
    stock: Optional[str] = None
    upc: Optional[str] = None
    volume_high: Optional[str] = None
    volume_length: Optional[str] = None
    volume_width: Optional[str] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None
