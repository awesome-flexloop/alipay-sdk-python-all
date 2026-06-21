#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportDaijiaPayNotifyModel(AlipayModel):
    discount_amount: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_time: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None
