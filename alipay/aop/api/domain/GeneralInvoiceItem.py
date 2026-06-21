#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GeneralInvoiceItem(AlipayModel):
    amount: Optional[str] = None
    item_name: Optional[str] = None
    item_no: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    row_type: Optional[str] = None
    specification: Optional[str] = None
    sum_price: Optional[str] = None
    tax: Optional[str] = None
    tax_price: Optional[str] = None
    tax_rate: Optional[str] = None
    unit: Optional[str] = None
    zero_rate_flag: Optional[str] = None
