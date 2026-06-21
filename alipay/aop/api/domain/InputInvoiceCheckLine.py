#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceCheckLine(AlipayModel):
    amount: Optional[str] = None
    currency: Optional[str] = None
    duty_free_flag: Optional[str] = None
    measurement_unit: Optional[str] = None
    product_name: Optional[str] = None
    product_specification: Optional[str] = None
    quantity: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_exclusive_amt: Optional[str] = None
    tax_rate: Optional[str] = None
    unit_price: Optional[str] = None
