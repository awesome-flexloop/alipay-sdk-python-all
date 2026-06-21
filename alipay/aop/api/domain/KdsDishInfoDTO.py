#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KdsDishGroupInfoDTO import KdsDishGroupInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KdsDishInfoDTO(AlipayModel):
    cook_cost: Optional[str] = None
    dish_group_info: Optional[List[KdsDishGroupInfoDTO]] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_sku_id: Optional[str] = None
    dish_unit: Optional[str] = None
    ext_info: Optional[str] = None
    max_cook_num: Optional[str] = None
    memo: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_dish_info: Optional[str] = None
    out_dish_sku_id: Optional[str] = None
    practice_desc: Optional[str] = None
    practice_id: Optional[str] = None
    quantity: Optional[str] = None
    sales_properties: Optional[str] = None
    sku_spec_desc: Optional[str] = None
    spec_id: Optional[str] = None
    type: Optional[str] = None
