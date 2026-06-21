#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketInfoDTO(AlipayModel):
    city: Optional[str] = None
    event_end_time: Optional[str] = None
    event_id: Optional[str] = None
    event_name: Optional[str] = None
    event_start_time: Optional[str] = None
    location_name: Optional[str] = None
    performance_seats: Optional[str] = None
    ticket_id: Optional[str] = None
    ticket_link: Optional[str] = None
    ticket_type: Optional[str] = None
