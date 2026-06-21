#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyProductConfigInfo import CompanyProductConfigInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyProductInfo(AlipayModel):
    company_product_config: Optional[List[CompanyProductConfigInfo]] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
