#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceDetail import InvoiceDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreInvoiceData(AlipayModel):
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_telephone: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_amount_currency: Optional[str] = None
    invoice_details: Optional[List[InvoiceDetail]] = None
    invoice_note: Optional[str] = None
    memo: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_telephone: Optional[str] = None
