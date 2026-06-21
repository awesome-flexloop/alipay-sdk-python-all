#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourTicketInfo(AlipayModel):
    ticket_id: Optional[str] = None
    ticket_name: Optional[str] = None
    ticket_price: Optional[str] = None
    ticket_target_audience: Optional[str] = None
