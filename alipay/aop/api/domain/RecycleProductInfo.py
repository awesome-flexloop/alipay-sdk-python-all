#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleProductInfo(AlipayModel):
    brand_code: Optional[str] = None
    category_code: Optional[str] = None
    entity_image_url_list: Optional[str] = None
    invoice_image_url_list: Optional[str] = None
    product_code: Optional[str] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[str] = None
    quantity_max: Optional[str] = None
    quantity_min: Optional[str] = None
    unit: Optional[str] = None
    unit_price: Optional[str] = None
