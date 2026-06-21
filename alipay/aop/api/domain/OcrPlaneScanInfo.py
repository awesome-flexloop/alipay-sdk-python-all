#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcrPlaneScanInfo(AlipayModel):
    destination: Optional[str] = None
    flight_no: Optional[str] = None
    invoice_date: Optional[str] = None
    origin: Optional[str] = None
    passenger: Optional[str] = None
    price: Optional[str] = None
    remark: Optional[str] = None
    seat_class: Optional[str] = None
