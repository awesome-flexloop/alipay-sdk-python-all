#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbIsvMaCode import KbIsvMaCode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeTicketTicketcodeSendModel(AlipayModel):
    isv_ma_list: Optional[List[KbIsvMaCode]] = None
    order_no: Optional[str] = None
    request_id: Optional[str] = None
    send_order_no: Optional[str] = None
    send_token: Optional[str] = None
    valid_end: Optional[str] = None
    valid_start: Optional[str] = None
