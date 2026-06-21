#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenInvoiceTravelInfo(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    destination: Optional[str] = None
    origin: Optional[str] = None
    travel_date: Optional[str] = None
    traveller_name: Optional[str] = None
    vehicle_level: Optional[str] = None
    vehicle_type: Optional[str] = None
