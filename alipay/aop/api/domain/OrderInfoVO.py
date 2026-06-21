#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderInfoVO(AlipayModel):
    cancel_time: Optional[str] = None
    confirm_time: Optional[str] = None
    create_time: Optional[str] = None
    delivery_time: Optional[str] = None
    delivery_type: Optional[str] = None
    finish_time: Optional[str] = None
    mi_type: Optional[str] = None
    note: Optional[str] = None
    open_id: Optional[str] = None
    order_scene: Optional[str] = None
    order_seq: Optional[str] = None
    order_status: Optional[str] = None
    pay_time: Optional[str] = None
    pick_type: Optional[str] = None
    pre_order_type: Optional[str] = None
    predict_delivery_end_time: Optional[str] = None
    predict_delivery_start_time: Optional[str] = None
    quantity: Optional[str] = None
    rx_type: Optional[str] = None
    update_time: Optional[str] = None
    user_expect_end_time: Optional[str] = None
    user_expect_start_time: Optional[str] = None
    user_id: Optional[str] = None
    weight: Optional[str] = None
