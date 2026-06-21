#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceSyncCheckDTO(AlipayModel):
    buyer_tax_no: Optional[str] = None
    check_code: Optional[str] = None
    currency: Optional[str] = None
    full_electronic_flag: Optional[str] = None
    invoice_amt: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_type: Optional[str] = None
    platform_code: Optional[str] = None
    tax_amt: Optional[str] = None
