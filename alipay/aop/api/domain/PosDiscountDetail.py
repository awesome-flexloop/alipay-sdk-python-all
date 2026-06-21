#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDiscountDetail(AlipayModel):
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    discount_name: Optional[str] = None
    discount_type: Optional[str] = None
    dish_id: Optional[str] = None
    dish_main_out_detail_no: Optional[str] = None
    dish_out_detail_no: Optional[str] = None
    dish_sku_id: Optional[str] = None
    ext_info: Optional[str] = None
    ext_info_str: Optional[str] = None
    mrt_discount: Optional[str] = None
    rt_discount: Optional[str] = None
    target_user_type: Optional[str] = None
    used_item_id: Optional[str] = None
