#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillResult(AlipayModel):
    activity_batch_no: Optional[str] = None
    activity_type: Optional[str] = None
    bank_bill_no: Optional[str] = None
    bank_discount_amount: Optional[str] = None
    card_type: Optional[str] = None
    discount_name: Optional[str] = None
    order_amount: Optional[str] = None
    pay_date: Optional[str] = None
    pay_time: Optional[str] = None
    real_pay_amount: Optional[str] = None
    scene: Optional[str] = None
    sub_scene: Optional[str] = None
    trade_channel: Optional[str] = None
