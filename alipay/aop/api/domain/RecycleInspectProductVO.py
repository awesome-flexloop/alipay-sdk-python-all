#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleInspectDigitalProductOpenVO import RecycleInspectDigitalProductOpenVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleInspectProductVO(AlipayModel):
    digital_product_info: Optional[RecycleInspectDigitalProductOpenVO] = None
    inspect_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    out_sku_name: Optional[str] = None
    product_category: Optional[str] = None
    product_code: Optional[str] = None
