#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarPayafteruseRefundModel(AlipayModel):
    deduct_out_trade_no: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_out_request_no: Optional[str] = None
    refund_reason: Optional[str] = None
    user_id: Optional[str] = None
