#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CompanyProductConfig import CompanyProductConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanyproductModifyModel(AlipayModel):
    product_config: Optional[CompanyProductConfig] = None
    product_id: Optional[str] = None
    tax_no: Optional[str] = None
