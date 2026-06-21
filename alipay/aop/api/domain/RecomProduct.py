#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProdResource import ProdResource
from alipay.aop.api.domain.RecomPlan import RecomPlan
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecomProduct(AlipayModel):
    base_premium: Optional[str] = None
    biz_data: Optional[str] = None
    company_id: Optional[str] = None
    company_name: Optional[str] = None
    company_seller_id: Optional[str] = None
    company_seller_nick: Optional[str] = None
    company_service_phone: Optional[str] = None
    csu_no: Optional[str] = None
    max_quan: Optional[str] = None
    name: Optional[str] = None
    plans: Optional[RecomPlan] = None
    premium: Optional[str] = None
    prod_no: Optional[str] = None
    recom_flow_no: Optional[str] = None
    resource_list: Optional[List[ProdResource]] = None
    resources: Optional[ProdResource] = None
    restriction_type: Optional[str] = None
    sum_insured: Optional[str] = None
    type: Optional[str] = None
