#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDetail(AlipayModel):
    actual_amount: Optional[str] = None
    actual_pay_time: Optional[str] = None
    actual_royalty_price: Optional[str] = None
    installment_id: Optional[str] = None
    pay_channel: Optional[str] = None
    period: Optional[str] = None
    royalty_deliver_type: Optional[str] = None
    royalty_time: Optional[str] = None
    royalty_trade_no: Optional[str] = None
    stage: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
    type: Optional[str] = None
