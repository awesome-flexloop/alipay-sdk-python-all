#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VenueOrderTradeInfo(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    id: Optional[str] = None
    open_id: Optional[str] = None
    operation_time: Optional[str] = None
    partner_id: Optional[str] = None
    refund_request_no: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
    user_id: Optional[str] = None
