#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDishGroupDetailModel(AlipayModel):
    add_price: Optional[str] = None
    detail_count: Optional[str] = None
    detail_dish_id: Optional[str] = None
    detail_dish_name: Optional[str] = None
    detail_is_default: Optional[str] = None
    detail_sku_id: Optional[str] = None
    detail_sku_spec_name: Optional[str] = None
    detail_sku_unit_name: Optional[str] = None
    detail_sort: Optional[str] = None
    group_id: Optional[str] = None
