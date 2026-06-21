#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonSingleproductConsultModel(AlipayModel):
    biz_id: Optional[str] = None
    order_dto: Optional[EcomOrderDTO] = None
    partner_org_id: Optional[str] = None
    product_plan_id: Optional[str] = None
