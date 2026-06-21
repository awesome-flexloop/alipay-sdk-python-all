#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanyclerkModifyModel(AlipayModel):
    clerk_name: Optional[str] = None
    clerk_no: Optional[str] = None
    clerk_permit_list: Optional[str] = None
    clerk_phone: Optional[str] = None
    company_clerk_id: Optional[str] = None
    tax_no: Optional[str] = None
