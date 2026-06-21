#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsMktFactorDTO import InsMktFactorDTO
from alipay.aop.api.domain.InsMktObjectDTO import InsMktObjectDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingDiscountDecisionModel(AlipayModel):
    account_id: Optional[str] = None
    account_type: Optional[str] = None
    business_type: Optional[str] = None
    factors: Optional[List[InsMktFactorDTO]] = None
    market_types: Optional[str] = None
    mkt_objects: Optional[List[InsMktObjectDTO]] = None
    request_id: Optional[str] = None
