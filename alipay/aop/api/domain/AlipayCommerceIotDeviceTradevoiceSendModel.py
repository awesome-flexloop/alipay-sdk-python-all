#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceTradevoiceSendModel(AlipayModel):
    amount: Optional[str] = None
    biz_tid: Optional[str] = None
    msg_id: Optional[str] = None
    out_order_no: Optional[str] = None
    smid: Optional[str] = None
    trade_id: Optional[str] = None
    trade_type: Optional[str] = None
