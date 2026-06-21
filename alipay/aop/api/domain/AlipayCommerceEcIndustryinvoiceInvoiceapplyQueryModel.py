#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcIndustryinvoiceInvoiceapplyQueryModel(AlipayModel):
    invoice_apply_id: Optional[str] = None
    outer_apply_id: Optional[str] = None
    product_id: Optional[str] = None
    tax_no: Optional[str] = None
