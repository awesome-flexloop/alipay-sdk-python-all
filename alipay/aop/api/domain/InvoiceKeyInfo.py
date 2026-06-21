#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceKeyInfo(AlipayModel):
    invoice_merchant_name: Optional[str] = None
    is_support_invoice: Optional[str] = None
    tax_num: Optional[str] = None
