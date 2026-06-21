#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotSnCreateModel(AlipayModel):
    content: Optional[str] = None
    create_count: Optional[str] = None
    hardware_product_id: Optional[str] = None
    item_id: Optional[str] = None
    pcba: Optional[str] = None
    product_series: Optional[str] = None
    rule_id: Optional[str] = None
    supplier_id: Optional[str] = None
