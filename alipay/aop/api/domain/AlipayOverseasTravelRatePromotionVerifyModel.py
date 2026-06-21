#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelRatePromotionVerifyModel(AlipayModel):
    extend_param: Optional[str] = None
    open_id: Optional[str] = None
    travel_promotion_id: Optional[str] = None
    user_id: Optional[str] = None
