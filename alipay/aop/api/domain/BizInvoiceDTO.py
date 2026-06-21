#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizInvoiceDTO(AlipayModel):
    amount: Optional[str] = None
    excluding_tax_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_type: Optional[str] = None
    invoice_urls: Optional[str] = None
    red: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_rate: Optional[str] = None
