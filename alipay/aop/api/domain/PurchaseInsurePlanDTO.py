#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseInsurePlanDTO(AlipayModel):
    current_selected: Optional[str] = None
    ins_period: Optional[InsPeriodDTO] = None
    insure_plan_name: Optional[str] = None
    original_refer_premium: Optional[str] = None
    per_refer_premium: Optional[str] = None
    per_refer_sum_insured: Optional[str] = None
    product_plan_id: Optional[str] = None
    quote_id: Optional[str] = None
    recommend: Optional[str] = None
    refer_discount_rate: Optional[str] = None
    refer_premium_rate: Optional[str] = None
