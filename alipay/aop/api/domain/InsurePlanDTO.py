#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsurePlanDTO(AlipayModel):
    discount_rate: Optional[str] = None
    ins_period: Optional[InsPeriodDTO] = None
    insure_plan_name: Optional[str] = None
    market_reference_price: Optional[str] = None
    original_premium: Optional[str] = None
    original_premium_yuan: Optional[str] = None
    premium: Optional[str] = None
    premium_rate: Optional[str] = None
    premium_yuan: Optional[str] = None
    product_plan_id: Optional[str] = None
    quote_id: Optional[str] = None
    recommend: Optional[str] = None
    sum_insured: Optional[str] = None
    sum_insured_yuan: Optional[str] = None
