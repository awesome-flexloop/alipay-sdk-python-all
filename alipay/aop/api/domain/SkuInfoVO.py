#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuInfoVO(AlipayModel):
    price: Optional[str] = None
    sale_status: Optional[str] = None
    shelf_code: Optional[str] = None
    sku_code: Optional[str] = None
    sku_id: Optional[str] = None
    spec: Optional[str] = None
    upc: Optional[str] = None
    volume_high: Optional[str] = None
    volume_length: Optional[str] = None
    volume_width: Optional[str] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None
    weight_v_2: Optional[str] = None
