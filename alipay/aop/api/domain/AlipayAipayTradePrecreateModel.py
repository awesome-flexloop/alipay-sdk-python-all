#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAipayTradePrecreateModel(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    request_channel_source: Optional[str] = None
