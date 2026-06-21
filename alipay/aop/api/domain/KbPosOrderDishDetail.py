#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NameOuterIdPair import NameOuterIdPair
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbPosOrderDishDetail(AlipayModel):
    change_price: Optional[str] = None
    change_reason: Optional[str] = None
    cook_id: Optional[str] = None
    cook_version: Optional[str] = None
    discountable: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_num: Optional[str] = None
    dish_unit: Optional[str] = None
    dish_version: Optional[str] = None
    ext_info: Optional[str] = None
    has_change: Optional[str] = None
    main_flag: Optional[str] = None
    main_out_detail_no: Optional[str] = None
    make_status: Optional[str] = None
    member_price: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    order_time: Optional[str] = None
    out_detail_no: Optional[str] = None
    outer_id: Optional[str] = None
    practice_info: Optional[str] = None
    practice_price: Optional[str] = None
    refund_reason: Optional[str] = None
    refund_time: Optional[str] = None
    remind_time: Optional[str] = None
    sales_properties: Optional[str] = None
    sales_properties_ext: Optional[List[NameOuterIdPair]] = None
    sell_price: Optional[str] = None
    sku_id: Optional[str] = None
    sort: Optional[str] = None
    spec_name: Optional[str] = None
    spec_name_ext: Optional[List[NameOuterIdPair]] = None
    type: Optional[str] = None
    user_identity: Optional[str] = None
    wake_status: Optional[str] = None
