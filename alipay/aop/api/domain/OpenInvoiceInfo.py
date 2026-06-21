#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenInvoiceItem import OpenInvoiceItem
from alipay.aop.api.domain.OpenInvoiceTravelInfo import OpenInvoiceTravelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenInvoiceInfo(AlipayModel):
    apply_id: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_tel: Optional[str] = None
    check_code: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    file_type: Optional[str] = None
    file_url: Optional[str] = None
    img_url: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_amount_without_tax: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_item_list: Optional[List[OpenInvoiceItem]] = None
    invoice_kind: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_tag: Optional[str] = None
    invoice_tax_amount: Optional[str] = None
    invoice_tax_rate: Optional[str] = None
    invoice_type: Optional[str] = None
    machine_code: Optional[str] = None
    original_invoice_code: Optional[str] = None
    original_invoice_no: Optional[str] = None
    password_area: Optional[str] = None
    payee: Optional[str] = None
    qr_code_text: Optional[str] = None
    red_remarks: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_tel: Optional[str] = None
    travel_info_list: Optional[List[OpenInvoiceTravelInfo]] = None
