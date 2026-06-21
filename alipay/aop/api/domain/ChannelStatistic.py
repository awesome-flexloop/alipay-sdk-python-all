#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelStatistic(AlipayModel):
    pay_channel: Optional[str] = None
    refund_amount: Optional[str] = None
    settle_amount: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_count: Optional[str] = None
