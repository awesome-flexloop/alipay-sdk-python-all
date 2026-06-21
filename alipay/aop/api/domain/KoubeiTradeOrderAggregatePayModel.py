#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeOrderAggregatePayModel(AlipayModel):
    auth_code: Optional[str] = None
    order_channel: Optional[str] = None
    out_order_no: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
    subject: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
    un_discount_amount: Optional[str] = None
