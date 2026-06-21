#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceItemQueryOpenModel import InvoiceItemQueryOpenModel
from alipay.aop.api.domain.InvoiceTitleQueryOpenModel import InvoiceTitleQueryOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceQueryOpenModel(AlipayModel):
    apply_from: Optional[str] = None
    check_code: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    einv_code: Optional[str] = None
    einv_no: Optional[str] = None
    ex_tax_amount: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_content: Optional[List[InvoiceItemQueryOpenModel]] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_title: Optional[InvoiceTitleQueryOpenModel] = None
    invoice_type: Optional[str] = None
    m_short_name: Optional[str] = None
    ori_blue_inv_code: Optional[str] = None
    ori_blue_inv_no: Optional[str] = None
    out_apply_id: Optional[str] = None
    out_extends: Optional[str] = None
    out_trade_no: Optional[str] = None
    payee: Optional[str] = None
    payee_address: Optional[str] = None
    payee_bank_account: Optional[str] = None
    payee_bank_name: Optional[str] = None
    payee_register_name: Optional[str] = None
    payee_register_no: Optional[str] = None
    payee_tel: Optional[str] = None
    preview_image_url: Optional[str] = None
    sub_m_short_name: Optional[str] = None
    sum_tax_amount: Optional[str] = None
    trade_date: Optional[str] = None
    user_id: Optional[str] = None
