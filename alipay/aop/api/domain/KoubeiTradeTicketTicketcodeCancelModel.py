#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketTicketcodeCancelModel(AlipayModel):
    code_type: Optional[str] = None
    order_no: Optional[str] = None
    quantity: Optional[str] = None
    request_biz_no: Optional[str] = None
    request_id: Optional[str] = None
    ticket_code: Optional[str] = None
