#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceInsurequoteConsultModel(AlipayModel):
    buyer: Optional[EcomBuyerDTO] = None
    ins_period: Optional[InsPeriodDTO] = None
    item: Optional[EcomItemDTO] = None
    order_dto: Optional[EcomOrderDTO] = None
    partner_org_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
    sum_insured: Optional[str] = None
    user_client: Optional[str] = None
