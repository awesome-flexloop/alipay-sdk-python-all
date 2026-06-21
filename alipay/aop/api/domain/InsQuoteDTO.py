#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsQuoteDTO(AlipayModel):
    discount_rate: Optional[str] = None
    ins_period: Optional[InsPeriodDTO] = None
    inst_id: Optional[str] = None
    market_reference_price: Optional[str] = None
    original_premium: Optional[str] = None
    original_premium_rate: Optional[str] = None
    premium: Optional[str] = None
    premium_rate: Optional[str] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
    product_plan_id: Optional[str] = None
    quote_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    sum_insured: Optional[str] = None
