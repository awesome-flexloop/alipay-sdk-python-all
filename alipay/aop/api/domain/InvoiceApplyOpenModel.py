#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceItemApplyOpenModel import InvoiceItemApplyOpenModel
from alipay.aop.api.domain.InvoiceTitleApplyOpenModel import InvoiceTitleApplyOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceApplyOpenModel(AlipayModel):
    checker: Optional[str] = None
    clerk: Optional[str] = None
    ex_tax_amount: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_content: Optional[List[InvoiceItemApplyOpenModel]] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_title: Optional[InvoiceTitleApplyOpenModel] = None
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
    payer_contact_email: Optional[str] = None
    payer_contact_mobile: Optional[str] = None
    sum_tax_amount: Optional[str] = None
    tax_token: Optional[str] = None
    trade_date: Optional[str] = None
