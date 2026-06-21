#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsLiability import InsLiability
from alipay.aop.api.domain.InsMerchant import InsMerchant
from alipay.aop.api.domain.InsProdCoverage import InsProdCoverage
from alipay.aop.api.domain.InsProdResource import InsProdResource
from alipay.aop.api.domain.InsProdTag import InsProdTag
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsProduct(AlipayModel):
    coverages: Optional[InsProdCoverage] = None
    effect_date: Optional[str] = None
    invalid_date: Optional[str] = None
    is_sp: Optional[str] = None
    liabilities: Optional[List[InsLiability]] = None
    merchant: Optional[InsMerchant] = None
    prod_code: Optional[str] = None
    prod_desc: Optional[str] = None
    prod_name: Optional[str] = None
    prod_no: Optional[str] = None
    prod_version: Optional[str] = None
    real_premium: Optional[str] = None
    reduce_premium: Optional[str] = None
    resources: Optional[List[InsProdResource]] = None
    sales: Optional[str] = None
    short_name: Optional[str] = None
    sp_code: Optional[str] = None
    tags: Optional[List[InsProdTag]] = None
    total_premium: Optional[str] = None
