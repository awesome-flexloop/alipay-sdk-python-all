#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDeliveryInfoDTO(AlipayModel):
    available_areas: Optional[str] = None
    available_shops: Optional[str] = None
    deliver_scene: Optional[str] = None
    deliver_type: Optional[str] = None
