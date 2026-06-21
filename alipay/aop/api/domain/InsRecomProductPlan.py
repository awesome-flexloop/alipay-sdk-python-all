#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsProdResource import InsProdResource
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsRecomProductPlan(AlipayModel):
    continuous_frequency: Optional[str] = None
    insurance_id: Optional[str] = None
    insurance_name: Optional[str] = None
    name: Optional[str] = None
    period: Optional[str] = None
    premium: Optional[str] = None
    prod_name: Optional[str] = None
    prod_no: Optional[str] = None
    prod_version: Optional[str] = None
    product_code: Optional[str] = None
    product_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    recom_flow_no: Optional[str] = None
    resource_list: Optional[List[InsProdResource]] = None
    sale_plan_no: Optional[str] = None
    sum_insured: Optional[str] = None
