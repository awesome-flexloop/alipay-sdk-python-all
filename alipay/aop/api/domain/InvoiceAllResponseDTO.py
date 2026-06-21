#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceLineResponseDTO import InvoiceLineResponseDTO
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceAllResponseDTO(AlipayModel):
    attachment_name: Optional[str] = None
    attachment_oss_key: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_inst_id: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_telephone: Optional[str] = None
    exclude_tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_auth_date: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_line_list: Optional[List[InvoiceLineResponseDTO]] = None
    invoice_mail_status: Optional[str] = None
    invoice_mail_status_name: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_rcv_date: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_status_name: Optional[str] = None
    invoice_type: Optional[str] = None
    invoice_type_name: Optional[str] = None
    is_red: Optional[str] = None
    memo: Optional[str] = None
    relevant_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_custm_name: Optional[str] = None
    seller_ip_role_id: Optional[str] = None
    seller_mid: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_telephone: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
