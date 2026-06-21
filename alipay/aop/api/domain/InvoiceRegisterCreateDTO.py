#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceCompanyDTO import InvoiceCompanyDTO
from alipay.aop.api.domain.InvoiceContactDTO import InvoiceContactDTO
from alipay.aop.api.domain.InvoiceOrderDTO import InvoiceOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceRegisterCreateDTO(AlipayModel):
    invoice_company_dto: Optional[InvoiceCompanyDTO] = None
    invoice_contact_dto: Optional[InvoiceContactDTO] = None
    invoice_order_dto_list: Optional[List[InvoiceOrderDTO]] = None
    outer_id: Optional[str] = None
    platform_code: Optional[str] = None
    platform_user_id: Optional[str] = None
    product_code: Optional[str] = None
    register_type: Optional[str] = None
