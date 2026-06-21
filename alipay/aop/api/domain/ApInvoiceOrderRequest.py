#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApInvoiceLineOrderRequest import ApInvoiceLineOrderRequest
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApInvoiceOrderRequest(AlipayModel):
    ap_invoice_line_orders: Optional[List[ApInvoiceLineOrderRequest]] = None
    attachment_name: Optional[str] = None
    attachment_oss_key: Optional[str] = None
    biz_type: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_inst_id: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_telephone: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_receive_date: Optional[str] = None
    invoice_source: Optional[str] = None
    invoice_type: Optional[str] = None
    memo: Optional[str] = None
    red: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_ip_role_id: Optional[str] = None
    seller_mid: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_telephone: Optional[str] = None
