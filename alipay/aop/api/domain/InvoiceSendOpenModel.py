#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EinvTrade import EinvTrade
from alipay.aop.api.domain.InvoiceItemOpenModel import InvoiceItemOpenModel
from alipay.aop.api.domain.InvoiceTitleOpenModel import InvoiceTitleOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceSendOpenModel(AlipayModel):
    apply_id: Optional[str] = None
    check_code: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    ex_tax_amount: Optional[str] = None
    extend_fields: Optional[str] = None
    file_download_type: Optional[str] = None
    file_download_url: Optional[str] = None
    financial_electronic_type: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_content: Optional[List[InvoiceItemOpenModel]] = None
    invoice_date: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_title: Optional[InvoiceTitleOpenModel] = None
    invoice_type: Optional[str] = None
    open_id: Optional[str] = None
    ori_blue_inv_code: Optional[str] = None
    ori_blue_inv_no: Optional[str] = None
    out_invoice_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    payee: Optional[str] = None
    payee_address_tel: Optional[str] = None
    payee_bank_name_account: Optional[str] = None
    payee_register_name: Optional[str] = None
    payee_register_no: Optional[str] = None
    sum_amount: Optional[str] = None
    tax_amount: Optional[str] = None
    trade_list: Optional[List[EinvTrade]] = None
    user_id: Optional[str] = None
