#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.domain.InsUserTraceDTO import InsUserTraceDTO
from alipay.aop.api.domain.InsurePlanDTO import InsurePlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommercePreOrderModel(AlipayModel):
    buyer: Optional[EcomBuyerDTO] = None
    check_quote: Optional[str] = None
    insure_plan_dto: Optional[InsurePlanDTO] = None
    item: Optional[EcomItemDTO] = None
    order_dto: Optional[EcomOrderDTO] = None
    partner_org_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
    trace_list: Optional[List[InsUserTraceDTO]] = None
    user_client: Optional[str] = None
