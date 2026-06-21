#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvEmailInvoiceFileInfo(AlipayModel):
    file_download_url: Optional[str] = None
    file_id: Optional[str] = None
    file_type: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_type: Optional[str] = None
    payee_name: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_name: Optional[str] = None
    payer_register_no: Optional[str] = None
    tax_amount: Optional[str] = None
    without_tax_amount: Optional[str] = None
