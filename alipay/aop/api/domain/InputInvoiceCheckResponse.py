#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputInvoiceCheckLine import InputInvoiceCheckLine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceCheckResponse(AlipayModel):
    buyer_address_phone: Optional[str] = None
    buyer_bank_info: Optional[str] = None
    buyer_company_name: Optional[str] = None
    buyer_ou_code: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    cancellation_mark: Optional[str] = None
    check_code: Optional[str] = None
    currency: Optional[str] = None
    drawer: Optional[str] = None
    full_electronic_flag: Optional[str] = None
    input_invoice_check_line: Optional[List[InputInvoiceCheckLine]] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_remark: Optional[str] = None
    invoice_type: Optional[str] = None
    ofd_url: Optional[str] = None
    payee: Optional[str] = None
    pdf_url: Optional[str] = None
    reviewer: Optional[str] = None
    seller_address_phone: Optional[str] = None
    seller_bank_info: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    task_id: Optional[str] = None
    tax_amount: Optional[str] = None
