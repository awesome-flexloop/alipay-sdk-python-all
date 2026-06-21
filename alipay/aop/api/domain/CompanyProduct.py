#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CompanyProductConfig import CompanyProductConfig
from alipay.aop.api.domain.ProductInvoiceCheckResult import ProductInvoiceCheckResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyProduct(AlipayModel):
    check_error_list: Optional[ProductInvoiceCheckResult] = None
    company_account_id: Optional[str] = None
    company_product_config: Optional[CompanyProductConfig] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
