#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductZoneInfo import ProductZoneInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductCategoryInfo(AlipayModel):
    date: Optional[str] = None
    desc: Optional[str] = None
    name: Optional[str] = None
    out_category_id: Optional[str] = None
    zone_list: Optional[List[ProductZoneInfo]] = None
