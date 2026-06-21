#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpecificationInfo import SpecificationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ToppingsInfo(AlipayModel):
    category: Optional[str] = None
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    count: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    id: Optional[str] = None
    image: Optional[str] = None
    inventory: Optional[str] = None
    name: Optional[str] = None
    optional_specifications: Optional[List[SpecificationInfo]] = None
    price: Optional[str] = None
    sku_id: Optional[str] = None
    spec_id: Optional[str] = None
    spec_name: Optional[str] = None
    spu_id: Optional[str] = None
