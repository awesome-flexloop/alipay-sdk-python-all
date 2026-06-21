#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTrafficshareTradeRefundModel(AlipayModel):
    amount_unit: Optional[str] = None
    biz_scene: Optional[str] = None
    op_name: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_batch_id: Optional[str] = None
    refund_reason: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
