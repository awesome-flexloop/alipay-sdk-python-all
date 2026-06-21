#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanyclerkBatchqueryModel(AlipayModel):
    clerk_phone: Optional[str] = None
    clerk_role: Optional[str] = None
    company_clerk_id: Optional[str] = None
    out_clerk_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    tax_no: Optional[str] = None
