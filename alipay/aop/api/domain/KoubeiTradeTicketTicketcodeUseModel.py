#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketTicketcodeUseModel(AlipayModel):
    code_type: Optional[str] = None
    ext: Optional[str] = None
    gmt_biz: Optional[str] = None
    order_no: Optional[str] = None
    quantity: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    ticket_code: Optional[str] = None
