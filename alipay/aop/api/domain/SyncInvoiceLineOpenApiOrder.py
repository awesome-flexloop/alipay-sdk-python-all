#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SyncInvoiceLineOpenApiOrder(AlipayModel):
    amt: Optional[str] = None
    currency: Optional[str] = None
    product_name: Optional[str] = None
    tax_amt: Optional[str] = None
    tax_rate: Optional[str] = None
