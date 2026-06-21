#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketInfo(AlipayModel):
    address: Optional[str] = None
    end_time: Optional[str] = None
    resv_type: Optional[str] = None
    shop: Optional[str] = None
    ticket_no: Optional[str] = None
    time: Optional[str] = None
    type: Optional[str] = None
