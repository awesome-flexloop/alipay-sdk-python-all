#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportMallOrderCreateModel(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    car_series: Optional[str] = None
    car_series_name: Optional[str] = None
    create_by: Optional[str] = None
    create_time: Optional[str] = None
    discount_price: Optional[str] = None
    ecology_status: Optional[str] = None
    first_pay_type: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_price: Optional[str] = None
    goods_supplier: Optional[str] = None
    goods_type_id: Optional[str] = None
    goods_type_name: Optional[str] = None
    iccid: Optional[str] = None
    item_type: Optional[str] = None
    order_biz_type: Optional[str] = None
    order_channel: Optional[str] = None
    order_invalid_reason: Optional[str] = None
    order_status: Optional[str] = None
    parent_order_no: Optional[str] = None
    pay_time: Optional[str] = None
    quantity: Optional[str] = None
    recharge_phone: Optional[str] = None
    request_id: Optional[str] = None
    second_pay_type: Optional[str] = None
    shop_order_no: Optional[str] = None
    sid: Optional[str] = None
    spu_id: Optional[str] = None
    tenant_id: Optional[str] = None
    third_create_time: Optional[str] = None
    third_id: Optional[str] = None
    third_order_status: Optional[str] = None
    third_payment_time: Optional[str] = None
    total_amount: Optional[str] = None
    trade_price: Optional[str] = None
    update_by: Optional[str] = None
    update_time: Optional[str] = None
    user_phone: Optional[str] = None
    valid_time: Optional[str] = None
    vin: Optional[str] = None
