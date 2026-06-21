#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceCompanyInfo import InvoiceCompanyInfo
from alipay.aop.api.domain.InvoiceContactInfo import InvoiceContactInfo
from alipay.aop.api.domain.InvoiceOrderInfo import InvoiceOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceRegisterCreateModel(AlipayModel):
    contact_info: Optional[InvoiceContactInfo] = None
    ext_json: Optional[str] = None
    invoice_company: Optional[InvoiceCompanyInfo] = None
    invoice_order: Optional[List[InvoiceOrderInfo]] = None
    m_short_name: Optional[str] = None
    outer_id: Optional[str] = None
    platform_code: Optional[str] = None
    platform_user_id: Optional[str] = None
    register_type: Optional[str] = None
    sub_m_short_name: Optional[str] = None
