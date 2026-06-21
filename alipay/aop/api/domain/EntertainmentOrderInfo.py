#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntertainmentOrderInfo(AlipayModel):
    alipay_trade_no: Optional[str] = None
    alipay_uid: Optional[str] = None
    complete_time: Optional[str] = None
    create_time: Optional[str] = None
    ext_param: Optional[str] = None
    goods_code: Optional[str] = None
    goods_name: Optional[str] = None
    isv_code: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    pay_time: Optional[str] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[str] = None
    total_payment: Optional[str] = None
    unit_price: Optional[str] = None
    user_account: Optional[str] = None
