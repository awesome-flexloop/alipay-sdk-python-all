#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductDetailInfo(AlipayModel):
    category_lv_1_code: Optional[str] = None
    category_lv_1_name: Optional[str] = None
    category_lv_2_code: Optional[str] = None
    category_lv_2_name: Optional[str] = None
    category_lv_3_code: Optional[str] = None
    category_lv_3_name: Optional[str] = None
    platform_id: Optional[str] = None
    product_title: Optional[str] = None
