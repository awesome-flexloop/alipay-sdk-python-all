#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineTradeResult(AlipayModel):
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    message: Optional[str] = None
    need_retry: Optional[str] = None
    next_try_time: Optional[str] = None
    out_trade_no: Optional[str] = None
    result: Optional[str] = None
    trade_no: Optional[str] = None
