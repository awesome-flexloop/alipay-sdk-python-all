#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenInvoiceItem(AlipayModel):
    item_amount: Optional[str] = None
    item_name: Optional[str] = None
    item_num: Optional[str] = None
    item_spec: Optional[str] = None
    item_tax_amount: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_total_amount: Optional[str] = None
    item_unit: Optional[str] = None
