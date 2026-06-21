#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoicePassenger(AlipayModel):
    cert_no: Optional[str] = None
    departure: Optional[str] = None
    destination: Optional[str] = None
    passenger_name: Optional[str] = None
    seat_class: Optional[str] = None
    serial_no: Optional[str] = None
    travel_date: Optional[str] = None
    travel_method: Optional[str] = None
