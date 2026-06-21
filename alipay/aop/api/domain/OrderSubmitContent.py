#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubOrderContent import SubOrderContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderSubmitContent(AlipayModel):
    consignee_name: Optional[str] = None
    consignee_phone: Optional[str] = None
    delivery_address: Optional[str] = None
    discount_fee: Optional[str] = None
    logistics_info: Optional[str] = None
    order_status: Optional[str] = None
    order_url: Optional[str] = None
    origin_fee: Optional[str] = None
    out_order_id: Optional[str] = None
    pay_date: Optional[str] = None
    pay_fee: Optional[str] = None
    shop_name: Optional[str] = None
    shop_url: Optional[str] = None
    unimall_sub_orders: Optional[List[SubOrderContent]] = None
