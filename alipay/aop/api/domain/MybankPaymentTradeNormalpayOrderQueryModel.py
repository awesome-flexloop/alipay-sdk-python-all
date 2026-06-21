#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeNormalpayOrderQueryModel(AlipayModel):
    biz_channel: Optional[str] = None
    buyer_info: Optional[str] = None
    order_no: Optional[str] = None
    request_no: Optional[str] = None
    seller_info: Optional[str] = None
