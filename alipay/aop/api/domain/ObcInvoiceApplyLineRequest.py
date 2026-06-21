#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObcInvoiceObjectRequest import ObcInvoiceObjectRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObcInvoiceApplyLineRequest(AlipayModel):
    currency_code: Optional[str] = None
    details: Optional[List[ObcInvoiceObjectRequest]] = None
    invoice_amount: Optional[str] = None
    invoice_specification: Optional[str] = None
    price: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_rate: Optional[str] = None
    unit: Optional[str] = None
