#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallCenterTradeApplyParams(AlipayModel):
    broker_id: Optional[str] = None
    buyer_name: Optional[str] = None
    currency: Optional[str] = None
    expire_time: Optional[str] = None
    out_trade_no: Optional[str] = None
    promo_params: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
