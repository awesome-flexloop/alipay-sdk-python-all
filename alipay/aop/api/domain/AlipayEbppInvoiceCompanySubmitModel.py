#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceCompanyInfo import InvoiceCompanyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceCompanySubmitModel(AlipayModel):
    ext_json: Optional[str] = None
    invoice_company: Optional[InvoiceCompanyInfo] = None
    m_short_name: Optional[str] = None
    platform_code: Optional[str] = None
    platform_user_id: Optional[str] = None
    register_id: Optional[str] = None
    sub_m_short_name: Optional[str] = None
