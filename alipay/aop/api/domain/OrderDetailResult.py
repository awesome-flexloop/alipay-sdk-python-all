#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDetailResult(AlipayModel):
    app_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    seller_id: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_status: Optional[str] = None
