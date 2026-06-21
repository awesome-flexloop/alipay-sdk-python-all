#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizInvoiceDTO import BizInvoiceDTO
from alipay.aop.api.domain.CompanyInfoRequestDTO import CompanyInfoRequestDTO
from alipay.aop.api.domain.GfsmartpayExtInfo import GfsmartpayExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizInvoiceBillInfoDTO(AlipayModel):
    amount: Optional[str] = None
    bill_desc: Optional[str] = None
    biz_code: Optional[str] = None
    biz_document_nos: Optional[str] = None
    company_info: Optional[CompanyInfoRequestDTO] = None
    create_invoice_notify: Optional[str] = None
    currency_code: Optional[str] = None
    deduct_strategy: Optional[str] = None
    ext_info: Optional[GfsmartpayExtInfo] = None
    idempotent_id: Optional[str] = None
    invoices: Optional[List[BizInvoiceDTO]] = None
    is_async: Optional[str] = None
    operator: Optional[str] = None
    related_document_nos: Optional[str] = None
    source_type: Optional[str] = None
