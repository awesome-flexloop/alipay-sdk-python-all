#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MicroPayOrderDetail(AlipayModel):
    alipay_order_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    available_amount: Optional[str] = None
    create_time: Optional[str] = None
    expire_time: Optional[str] = None
    freeze_amount: Optional[str] = None
    memo: Optional[str] = None
    merchant_order_no: Optional[str] = None
    modified_time: Optional[str] = None
    order_status: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_confirm: Optional[str] = None
