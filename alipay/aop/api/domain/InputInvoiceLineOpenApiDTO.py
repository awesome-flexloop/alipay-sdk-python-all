#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceLineOpenApiDTO(AlipayModel):
    amount: Optional[str] = None
    currency: Optional[str] = None
    excluding_tax_amount: Optional[str] = None
    goods_desc: Optional[str] = None
    id: Optional[str] = None
    invoice_id: Optional[str] = None
    model: Optional[str] = None
    quantity: Optional[str] = None
    quantity_unit: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_categories: Optional[str] = None
    tax_rate: Optional[str] = None
    unit_price: Optional[str] = None
