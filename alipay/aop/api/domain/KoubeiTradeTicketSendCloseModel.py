#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketSendCloseModel(AlipayModel):
    order_no: Optional[str] = None
    reason: Optional[str] = None
    request_id: Optional[str] = None
    send_order_no: Optional[str] = None
    send_token: Optional[str] = None
