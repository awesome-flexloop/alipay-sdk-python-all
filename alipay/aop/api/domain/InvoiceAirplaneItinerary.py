#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceAirplaneItinerary(AlipayModel):
    baggage: Optional[str] = None
    carrier: Optional[str] = None
    departure: Optional[str] = None
    departure_date: Optional[str] = None
    departure_time: Optional[str] = None
    destination: Optional[str] = None
    expiry_date: Optional[str] = None
    flight_no: Optional[str] = None
    passenger_class: Optional[str] = None
    seat_class: Optional[str] = None
    valid_date: Optional[str] = None
