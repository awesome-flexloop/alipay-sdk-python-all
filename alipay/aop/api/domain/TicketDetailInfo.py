#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketDetailInfo(AlipayModel):
    amount: Optional[str] = None
    end_station: Optional[str] = None
    end_station_name: Optional[str] = None
    quantity: Optional[str] = None
    start_station: Optional[str] = None
    start_station_name: Optional[str] = None
    status: Optional[str] = None
    ticket_price: Optional[str] = None
    ticket_type: Optional[str] = None
    trade_no: Optional[str] = None
