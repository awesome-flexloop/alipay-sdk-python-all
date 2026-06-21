#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbPosOrderDishDetail import KbPosOrderDishDetail
from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderInfoCreateModel(AlipayModel):
    business_type: Optional[str] = None
    channel: Optional[str] = None
    dinner_type: Optional[str] = None
    dish_details: Optional[List[KbPosOrderDishDetail]] = None
    ext_info: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    order_style: Optional[str] = None
    order_time: Optional[str] = None
    org_dv_sn: Optional[str] = None
    org_out_biz_no: Optional[str] = None
    other_amount: Optional[str] = None
    packing_amount: Optional[str] = None
    people_num: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
    service_amount: Optional[str] = None
    shop_id: Optional[str] = None
    table_time: Optional[str] = None
    take_no: Optional[str] = None
    take_style: Optional[str] = None
