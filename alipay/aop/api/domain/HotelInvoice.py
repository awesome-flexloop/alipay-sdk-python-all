#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelInvoice(AlipayModel):
    invoice_mode: Optional[str] = None
    invoice_purpose: Optional[str] = None
    invoice_type: Optional[str] = None
    order_invoice: Optional[str] = None
    postage_provider: Optional[str] = None
