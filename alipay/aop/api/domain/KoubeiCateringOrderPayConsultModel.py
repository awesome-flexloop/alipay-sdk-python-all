#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbPosOrderDishDetail import KbPosOrderDishDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderPayConsultModel(AlipayModel):
    apdid_token: Optional[str] = None
    dish_details: Optional[List[KbPosOrderDishDetail]] = None
    member_flag: Optional[str] = None
    other_amount: Optional[str] = None
    packing_amount: Optional[str] = None
    request_id: Optional[str] = None
    service_amount: Optional[str] = None
    shop_id: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None
