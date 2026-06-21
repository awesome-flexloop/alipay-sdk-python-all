#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeFastpayRefundQueryModel(AlipayModel):
    org_pid: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    query_options: Optional[str] = None
    trade_no: Optional[str] = None
