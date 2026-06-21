#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceDetail(AlipayModel):
    measurement_unit: Optional[str] = None
    product_name: Optional[str] = None
    product_specification: Optional[str] = None
    quantity: Optional[str] = None
    rate: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_amount_currency: Optional[str] = None
    tax_exclusive_amount: Optional[str] = None
    tax_exclusive_amount_currency: Optional[str] = None
    tax_rate: Optional[str] = None
