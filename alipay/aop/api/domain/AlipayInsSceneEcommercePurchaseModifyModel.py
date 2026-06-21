#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.domain.PurchaseInsurePlanDTO import PurchaseInsurePlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommercePurchaseModifyModel(AlipayModel):
    biz_data: Optional[str] = None
    check_quote: Optional[str] = None
    effect_time: Optional[str] = None
    end_time: Optional[str] = None
    item: Optional[EcomItemDTO] = None
    partner_org_id: Optional[str] = None
    purchase_contract_id: Optional[str] = None
    purchase_insure_plan_dto: Optional[PurchaseInsurePlanDTO] = None
    renew: Optional[str] = None
    renew_period: Optional[InsPeriodDTO] = None
    seller: Optional[EcomSellerDTO] = None
    total_amount: Optional[str] = None
    user_client: Optional[str] = None
