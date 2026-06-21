#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketTransInfo(AlipayModel):
    create_time: Optional[str] = None
    last_modify_time: Optional[str] = None
    quantity: Optional[str] = None
    ticket_trans_id: Optional[str] = None
    ticket_trans_type: Optional[str] = None
