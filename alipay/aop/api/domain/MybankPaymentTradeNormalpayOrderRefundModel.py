#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeNormalpayOrderRefundModel(AlipayModel):
    amount: Optional[str] = None
    currency_value: Optional[str] = None
    order_no: Optional[str] = None
    order_type: Optional[str] = None
    refund_type: Optional[str] = None
    remark: Optional[str] = None
    request_no: Optional[str] = None
    request_time: Optional[str] = None
