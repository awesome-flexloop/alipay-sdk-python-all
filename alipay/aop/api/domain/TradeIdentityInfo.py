#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeIdentityInfo(AlipayModel):
    trade_no: Optional[str] = None
    trade_pid: Optional[str] = None
    trade_shopid: Optional[str] = None
