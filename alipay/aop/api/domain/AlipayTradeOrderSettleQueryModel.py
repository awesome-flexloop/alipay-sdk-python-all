#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOrderSettleQueryModel(AlipayModel):
    out_request_no: Optional[str] = None
    settle_no: Optional[str] = None
    trade_no: Optional[str] = None
