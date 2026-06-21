#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketTicketcodeQueryModel(AlipayModel):
    shop_id: Optional[str] = None
    ticket_code: Optional[str] = None
