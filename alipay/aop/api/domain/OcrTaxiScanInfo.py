#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcrTaxiScanInfo(AlipayModel):
    get_off_time: Optional[str] = None
    get_on_time: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    passenger: Optional[str] = None
    price: Optional[str] = None
    travel_dist: Optional[str] = None
