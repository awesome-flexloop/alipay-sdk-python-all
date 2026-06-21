#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanyaccountQueryModel(AlipayModel):
    company_account_id: Optional[str] = None
    tax_no: Optional[str] = None
