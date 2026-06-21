#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosFixedDishGroupModel(AlipayModel):
    count: Optional[str] = None
    detail_sku_spec_name: Optional[str] = None
    detail_sku_unit_name: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    group_id: Optional[str] = None
    sell_price: Optional[str] = None
    sku_id: Optional[str] = None
    sort: Optional[str] = None
