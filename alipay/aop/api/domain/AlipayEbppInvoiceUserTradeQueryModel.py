#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceUserTradeQueryModel(AlipayModel):
    einv_trade_id: Optional[str] = None
    random: Optional[str] = None
    timestamp: Optional[str] = None
    token: Optional[str] = None
