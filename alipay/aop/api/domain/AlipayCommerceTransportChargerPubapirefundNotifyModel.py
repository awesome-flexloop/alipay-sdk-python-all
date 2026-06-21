#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPubapirefundNotifyModel(AlipayModel):
    open_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_order_id: Optional[str] = None
    refund_reason: Optional[str] = None
    refund_result: Optional[str] = None
    refund_time: Optional[str] = None
    start_charge_seq: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
