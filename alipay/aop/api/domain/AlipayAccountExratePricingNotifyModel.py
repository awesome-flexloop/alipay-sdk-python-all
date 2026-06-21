#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PricingVO import PricingVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountExratePricingNotifyModel(AlipayModel):
    client_id: Optional[str] = None
    inst: Optional[str] = None
    pricing_list: Optional[List[PricingVO]] = None
    segment_id: Optional[str] = None
    time_zone: Optional[str] = None
