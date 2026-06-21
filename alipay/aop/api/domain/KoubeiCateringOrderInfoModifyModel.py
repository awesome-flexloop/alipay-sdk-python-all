#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbPosOrderDishDetail import KbPosOrderDishDetail
from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderInfoModifyModel(AlipayModel):
    action: Optional[str] = None
    dish_details: Optional[List[KbPosOrderDishDetail]] = None
    ext_info: Optional[str] = None
    memo: Optional[str] = None
    other_amount: Optional[str] = None
    packing_amount: Optional[str] = None
    people_num: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
    service_amount: Optional[str] = None
    take_no: Optional[str] = None
