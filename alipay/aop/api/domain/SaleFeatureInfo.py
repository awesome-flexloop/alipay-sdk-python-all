#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleFeatureInfo(AlipayModel):
    is_sales_amount_a: Optional[str] = None
    is_sales_amount_b: Optional[str] = None
    is_sales_amount_c: Optional[str] = None
    is_sales_amount_d: Optional[str] = None
    is_sales_volume_a: Optional[str] = None
    is_sales_volume_b: Optional[str] = None
    is_sales_volume_c: Optional[str] = None
    is_sales_volume_d: Optional[str] = None
    item_num: Optional[str] = None
    month: Optional[str] = None
    sales_amount_mom: Optional[str] = None
    sales_amount_yoy: Optional[str] = None
