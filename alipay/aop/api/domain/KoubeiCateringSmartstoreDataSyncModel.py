#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BakingItemOperationData import BakingItemOperationData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringSmartstoreDataSyncModel(AlipayModel):
    baking_item_operation_data: Optional[BakingItemOperationData] = None
    browse_dishs: Optional[str] = None
    browse_time: Optional[str] = None
    buy_result: Optional[str] = None
    cabinet_open_time: Optional[str] = None
    carry_time: Optional[str] = None
    delivery_end_time: Optional[str] = None
    delivery_start_time: Optional[str] = None
    description: Optional[str] = None
    discount_price: Optional[str] = None
    item_discount_price: Optional[str] = None
    item_order_id: Optional[str] = None
    item_order_name: Optional[str] = None
    item_price: Optional[str] = None
    item_quantity: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_start_time: Optional[str] = None
    order_type: Optional[str] = None
    pay_time: Optional[str] = None
    pay_type: Optional[str] = None
    people: Optional[str] = None
    recognize_end_time: Optional[str] = None
    recognize_start_time: Optional[str] = None
    recognize_succeed: Optional[str] = None
    recommend_dishs: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    refund_time: Optional[str] = None
    scene: Optional[str] = None
    shop_id: Optional[str] = None
    table_number: Optional[str] = None
    total_price: Optional[str] = None
    user_id: Optional[str] = None
