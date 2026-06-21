#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleProductQueryModel(AlipayModel):
    brand_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_category_code: Optional[str] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
