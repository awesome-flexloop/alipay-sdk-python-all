#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryFatigueInfo import DeliveryFatigueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryDetailPositionContentVO(AlipayModel):
    fatigue_model: Optional[DeliveryFatigueInfo] = None
    scm_model: Optional[str] = None
    view_model: Optional[str] = None
