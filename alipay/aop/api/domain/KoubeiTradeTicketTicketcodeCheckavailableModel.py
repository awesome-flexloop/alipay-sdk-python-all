#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketTicketcodeCheckavailableModel(AlipayModel):
    order_no: Optional[str] = None
    quantity: Optional[str] = None
    request_id: Optional[str] = None
    send_order_no: Optional[str] = None
    send_token: Optional[str] = None
    shop_id: Optional[str] = None
    ticket_code: Optional[str] = None
