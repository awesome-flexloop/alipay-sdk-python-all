#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.domain.OpenApiInvoiceLineVO import OpenApiInvoiceLineVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOutputInvoiceVO(AlipayModel):
    attachment_name: Optional[str] = None
    attachment_oss_key: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_ip_role_id: Optional[str] = None
    buyer_mid: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_telephone: Optional[str] = None
    can_link: Optional[str] = None
    creator: Optional[str] = None
    drawer: Optional[str] = None
    elc_invoice_url: Optional[str] = None
    gmt_auth: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_relevant: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_channel: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_lines: Optional[List[OpenApiInvoiceLineVO]] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    is_online: Optional[str] = None
    is_red: Optional[str] = None
    last_moder: Optional[str] = None
    linked_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    mail_status: Optional[str] = None
    memo: Optional[str] = None
    no_bill_invoice_flag: Optional[str] = None
    payee: Optional[str] = None
    proforma_invoice_html: Optional[str] = None
    recent_mail_id: Optional[str] = None
    red_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    red_notice_no: Optional[str] = None
    reviewer: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_inst_id: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_telephone: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    template_url: Optional[str] = None
    tnt_inst_id: Optional[str] = None
