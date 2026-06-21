#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceItemContent import InvoiceItemContent
from alipay.aop.api.domain.InvoiceTitleModel import InvoiceTitleModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceModelContent(AlipayModel):
    apply_id: Optional[str] = None
    extend_fields: Optional[str] = None
    file_download_type: Optional[str] = None
    file_download_url: Optional[str] = None
    financial_electronic_type: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_content: Optional[List[InvoiceItemContent]] = None
    invoice_date: Optional[str] = None
    invoice_fake_code: Optional[str] = None
    invoice_file_data: Optional[str] = None
    invoice_img_url: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_operator: Optional[str] = None
    invoice_title: Optional[InvoiceTitleModel] = None
    invoice_type: Optional[str] = None
    open_id: Optional[str] = None
    original_blue_invoice_code: Optional[str] = None
    original_blue_invoice_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_invoice_id: Optional[str] = None
    register_address: Optional[str] = None
    register_bank_account: Optional[str] = None
    register_bank_name: Optional[str] = None
    register_name: Optional[str] = None
    register_no: Optional[str] = None
    register_phone_no: Optional[str] = None
    sum_amount: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_type: Optional[str] = None
    user_id: Optional[str] = None
