#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceBaseInfo(AlipayModel):
    check_code: Optional[str] = None
    invoice_amt: Optional[str] = None
    invoice_category: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_image: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_out_no: Optional[str] = None
    invoice_type: Optional[str] = None
    seller_company_name: Optional[str] = None
    tax_amt: Optional[str] = None
    tax_bureau_source: Optional[str] = None
