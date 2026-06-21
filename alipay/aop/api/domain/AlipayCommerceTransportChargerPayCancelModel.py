#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPayCancelModel(AlipayModel):
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    user_id: Optional[str] = None
