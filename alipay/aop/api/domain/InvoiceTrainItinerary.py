#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTrainItinerary(AlipayModel):
    departure: Optional[str] = None
    departure_time: Optional[str] = None
    destination: Optional[str] = None
    seat_class: Optional[str] = None
    seat_no: Optional[str] = None
    train_no: Optional[str] = None
