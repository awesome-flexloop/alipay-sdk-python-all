#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallDiscountDetail import MallDiscountDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneOrder(AlipayModel):
    buyer_user_id: Optional[str] = None
    discount_detail: Optional[List[MallDiscountDetail]] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    out_order_no: Optional[str] = None
    real_amount: Optional[str] = None
    scene_code: Optional[str] = None
    seller_user_id: Optional[str] = None
    status: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_success_time: Optional[str] = None
    trade_time: Optional[str] = None
