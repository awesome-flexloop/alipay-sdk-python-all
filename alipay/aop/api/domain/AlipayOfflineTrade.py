#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineTrade(AlipayModel):
    actual_order_time: Optional[str] = None
    amount: Optional[str] = None
    card_type: Optional[str] = None
    open_id: Optional[str] = None
    order_biz_context: Optional[str] = None
    out_trade_no: Optional[str] = None
    records: Optional[str] = None
    seller_login_name: Optional[str] = None
    subject: Optional[str] = None
    user_id: Optional[str] = None
