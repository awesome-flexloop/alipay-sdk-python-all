#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HelloBikePriceCondition import HelloBikePriceCondition
from alipay.aop.api.domain.HelloBikePriceConstraint import HelloBikePriceConstraint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceSmartpriceGetModel(AlipayModel):
    ad_source: Optional[str] = None
    base_price_cent: Optional[str] = None
    card_type_version: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    conditions: Optional[List[HelloBikePriceCondition]] = None
    constraints: Optional[List[HelloBikePriceConstraint]] = None
    default_promo_price_cent: Optional[str] = None
    from: Optional[str] = None
    high_price_cent: Optional[str] = None
    lower_price_cent: Optional[str] = None
    plat_form: Optional[str] = None
    rank: Optional[str] = None
    scene_code: Optional[str] = None
    system_code: Optional[str] = None
    trace_id: Optional[str] = None
    user_id: Optional[str] = None
