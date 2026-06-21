#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeBusinessOrderCloseModel(AlipayModel):
    order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    user_info_id: Optional[str] = None
    user_info_type: Optional[str] = None
