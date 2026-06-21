#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceItemContent(AlipayModel):
    item_amount: Optional[str] = None
    item_name: Optional[str] = None
    item_no: Optional[str] = None
    item_price: Optional[str] = None
    item_quantity: Optional[str] = None
    item_sum_price: Optional[str] = None
    item_tax_price: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_unit: Optional[str] = None
    row_type: Optional[str] = None
