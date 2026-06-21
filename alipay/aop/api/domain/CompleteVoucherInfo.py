#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceContentInfo import InvoiceContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompleteVoucherInfo(AlipayModel):
    anti_fake_code: Optional[str] = None
    check_sum: Optional[str] = None
    device_no: Optional[str] = None
    file_download_url: Optional[str] = None
    file_type: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_content_list: Optional[List[InvoiceContentInfo]] = None
    invoice_date: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_source: Optional[str] = None
    invoice_title: Optional[str] = None
    invoice_type: Optional[str] = None
    payee_address: Optional[str] = None
    payee_bank_account: Optional[str] = None
    payee_bank_name: Optional[str] = None
    payee_checker: Optional[str] = None
    payee_mobile: Optional[str] = None
    payee_name: Optional[str] = None
    payee_operator: Optional[str] = None
    payee_receiver: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_account: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_mobile: Optional[str] = None
    payer_name: Optional[str] = None
    payer_register_no: Optional[str] = None
    sum_price: Optional[str] = None
    sum_tax: Optional[str] = None
