#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArInvoiceLineOpenApiResponse import ArInvoiceLineOpenApiResponse
from alipay.aop.api.domain.ArRelInvoiceOpenApiResponse import ArRelInvoiceOpenApiResponse
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceOpenApiResponse(AlipayModel):
    ar_invoice_lines: Optional[List[ArInvoiceLineOpenApiResponse]] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_telephone: Optional[str] = None
    can_link: Optional[str] = None
    creator: Optional[str] = None
    drawer: Optional[str] = None
    elc_invoice_url: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_channel: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_moder: Optional[str] = None
    linked_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    mail_status: Optional[str] = None
    memo: Optional[str] = None
    no_bill_invoice_flag: Optional[str] = None
    online: Optional[str] = None
    out_business_no_list: Optional[str] = None
    payee: Optional[str] = None
    pdf_file_name: Optional[str] = None
    pdf_file_url: Optional[str] = None
    recent_mail_id: Optional[str] = None
    red: Optional[str] = None
    red_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    rel_blue_invoices: Optional[List[ArRelInvoiceOpenApiResponse]] = None
    rel_red_invoices: Optional[List[ArRelInvoiceOpenApiResponse]] = None
    reviewer: Optional[str] = None
    sales_product_name_list: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_telephone: Optional[str] = None
    tnt_inst_id: Optional[str] = None
