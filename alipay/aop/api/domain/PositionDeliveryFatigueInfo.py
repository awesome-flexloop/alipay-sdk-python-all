#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryFatigueInfo import DeliveryFatigueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PositionDeliveryFatigueInfo(AlipayModel):
    fatigue_model_info: Optional[List[DeliveryFatigueInfo]] = None
    position_code: Optional[str] = None
