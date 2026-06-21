#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceArrivalDetailDTO(AlipayModel):
    arrival_id: Optional[str] = None
    expense_id: Optional[str] = None
    ext_json: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    invoice_bill_id: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_line_id: Optional[str] = None
    use_amount: Optional[str] = None
    wht_amount: Optional[str] = None
    wht_rate: Optional[str] = None
