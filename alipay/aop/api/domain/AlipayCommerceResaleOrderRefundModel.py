#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleOrderRefundModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_refund_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_amount_type: Optional[str] = None
    refund_memo: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
