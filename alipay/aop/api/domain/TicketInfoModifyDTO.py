#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketInfoModifyDTO(AlipayModel):
    event_end_time: Optional[str] = None
    event_id: Optional[str] = None
    event_start_time: Optional[str] = None
    event_status: Optional[str] = None
    performance_seats: Optional[str] = None
    ticket_id: Optional[str] = None
    ticket_link: Optional[str] = None
    ticket_status: Optional[str] = None
