#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVO(AlipayModel):
    amount_discount: Optional[str] = None
    amount_item: Optional[str] = None
    amount_original: Optional[str] = None
    amount_user: Optional[str] = None
    commission_trade_nos: Optional[str] = None
    delivery_discount_fee: Optional[str] = None
    delivery_fee: Optional[str] = None
    delivery_price: Optional[str] = None
    distance_markup_price: Optional[str] = None
    merchant_receive: Optional[str] = None
    mi_amount: Optional[str] = None
    packing_fee: Optional[str] = None
    pay_num: Optional[str] = None
    self_trade_no: Optional[str] = None
    time_markup_price: Optional[str] = None
    yk_pay_no: Optional[str] = None
