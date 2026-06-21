#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderInvoiceItem import OrderInvoiceItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderInvoice(AlipayModel):
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_tel: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    clerk_cert_no: Optional[str] = None
    clerk_cert_type: Optional[str] = None
    img_file_url: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_amount_without_tax: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_status_message: Optional[str] = None
    invoice_tax_amount: Optional[str] = None
    invoice_type: Optional[str] = None
    order_invoice_item_list: Optional[List[OrderInvoiceItem]] = None
    payee: Optional[str] = None
    pdf_file_url: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_tel: Optional[str] = None
