#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DriverTradeInfo(AlipayModel):
    create_date: Optional[str] = None
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    risk_control: Optional[str] = None
    trade_no: Optional[str] = None
    trade_total_amount: Optional[str] = None
