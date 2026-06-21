#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceTradeDetail(AlipayModel):
    device_sn: Optional[str] = None
    item_name: Optional[str] = None
    max_dt: Optional[str] = None
    pay_mode: Optional[str] = None
    trade_amt: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
