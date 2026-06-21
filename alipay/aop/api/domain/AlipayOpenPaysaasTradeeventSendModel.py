#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPaysaasTradeeventSendModel(AlipayModel):
    amount: Optional[str] = None
    biz_tid: Optional[str] = None
    event_type: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_type: Optional[str] = None
    sn: Optional[str] = None
    start_time: Optional[str] = None
    supply_id: Optional[str] = None
    trade_id: Optional[str] = None
    trade_type: Optional[str] = None
