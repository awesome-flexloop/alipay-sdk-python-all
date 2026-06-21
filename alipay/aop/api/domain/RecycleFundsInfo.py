#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleFundsInfo(AlipayModel):
    fund_serial_no: Optional[str] = None
    funds_type: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
    user_wallet_id: Optional[str] = None
