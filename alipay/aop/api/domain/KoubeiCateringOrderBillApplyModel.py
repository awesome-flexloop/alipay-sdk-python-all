#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbPosBillDishDetail import KbPosBillDishDetail
from alipay.aop.api.domain.PosBillPayChannel import PosBillPayChannel
from alipay.aop.api.domain.PosDiscountDetail import PosDiscountDetail
from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderBillApplyModel(AlipayModel):
    bill_amount: Optional[str] = None
    discount_details: Optional[List[PosDiscountDetail]] = None
    dish_details: Optional[List[KbPosBillDishDetail]] = None
    ext_info: Optional[str] = None
    member_flag: Optional[str] = None
    memo: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_channels: Optional[List[PosBillPayChannel]] = None
    people_list: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
    receipt_amount: Optional[str] = None
    settle_time: Optional[str] = None
