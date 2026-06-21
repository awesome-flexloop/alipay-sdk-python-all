#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceLineInfoOrder(AlipayModel):
    duty_free_flag: Optional[str] = None
    duty_free_type: Optional[str] = None
    line_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    measurement_unit: Optional[str] = None
    product_name: Optional[str] = None
    product_specification: Optional[str] = None
    quantity: Optional[str] = None
    tax_rate: Optional[str] = None
    unit_amt: Optional[str] = None
