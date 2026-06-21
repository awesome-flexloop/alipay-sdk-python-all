#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceTradeResponse(AlipayModel):
    biz_tid: Optional[str] = None
    device_sn: Optional[str] = None
    iot_trade_error_type: Optional[str] = None
    item_id: Optional[str] = None
    terminal_sdk_sign_info: Optional[str] = None
    trade_finish_time: Optional[str] = None
    trade_no: Optional[str] = None
