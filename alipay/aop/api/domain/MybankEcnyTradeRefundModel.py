#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyTradeRefundModel(AlipayModel):
    merchant_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    trade_no: Optional[str] = None
