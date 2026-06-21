#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceRiskCheckModel(AlipayModel):
    buyer: Optional[EcomBuyerDTO] = None
    item: Optional[EcomItemDTO] = None
    order: Optional[EcomOrderDTO] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    risk_access_type: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
