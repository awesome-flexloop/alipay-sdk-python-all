#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanysupplierCreateModel(AlipayModel):
    account_type: Optional[str] = None
    outer_supplier_id: Optional[str] = None
    supplier_account_no: Optional[str] = None
    supplier_name: Optional[str] = None
    supplier_phone: Optional[str] = None
    tax_no: Optional[str] = None
