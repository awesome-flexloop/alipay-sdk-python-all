#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceAmountLimitDTO import InvoiceAmountLimitDTO
from alipay.aop.api.domain.InvoiceCompanyDTO import InvoiceCompanyDTO
from alipay.aop.api.domain.InvoiceOpenProductDTO import InvoiceOpenProductDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceCompanyQueryResult(AlipayModel):
    amount_limit_dto_list: Optional[List[InvoiceAmountLimitDTO]] = None
    invoice_company_dto: Optional[InvoiceCompanyDTO] = None
    invoice_open_product_dto_list: Optional[List[InvoiceOpenProductDTO]] = None
    register_id: Optional[str] = None
    register_status: Optional[str] = None
