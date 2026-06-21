#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInstEquityInfo(AlipayModel):
    available_begin_time: Optional[str] = None
    available_end_time: Optional[str] = None
    campaign_id: Optional[str] = None
    discount_amount: Optional[str] = None
    send_order_id: Optional[str] = None
    status: Optional[str] = None
    threshold_amount: Optional[str] = None
    transaction_id: Optional[str] = None
    user_id: Optional[str] = None
