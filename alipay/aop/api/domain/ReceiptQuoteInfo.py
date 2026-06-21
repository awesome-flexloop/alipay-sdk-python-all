#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptQuoteInfo(AlipayModel):
    base_currency: Optional[str] = None
    base_currency_unit: Optional[str] = None
    expiry_time: Optional[str] = None
    fx_rate: Optional[str] = None
    quote_id: Optional[str] = None
    source_currency: Optional[str] = None
    start_time: Optional[str] = None
    target_currency: Optional[str] = None
