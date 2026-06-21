#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EinvTrade import EinvTrade
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceElementModel(AlipayModel):
    expense_status: Optional[str] = None
    extend_fields: Optional[str] = None
    fake_code: Optional[str] = None
    file_type: Optional[str] = None
    has_pdf_file: Optional[str] = None
    has_risk: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_img_url: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_status: Optional[str] = None
    isv_contact: Optional[str] = None
    isv_name: Optional[str] = None
    logo_url: Optional[str] = None
    m_name: Optional[str] = None
    out_tax_amount: Optional[str] = None
    payee_name: Optional[str] = None
    payee_tax_no: Optional[str] = None
    payer_name: Optional[str] = None
    payer_tax_no: Optional[str] = None
    pdf_url: Optional[str] = None
    source: Optional[str] = None
    trade_list: Optional[List[EinvTrade]] = None
    trade_match_result: Optional[str] = None
