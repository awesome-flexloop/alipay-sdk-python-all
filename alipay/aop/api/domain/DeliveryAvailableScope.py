#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryAvailableCityCode import DeliveryAvailableCityCode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryAvailableScope(AlipayModel):
    delivery_available_city_code: Optional[DeliveryAvailableCityCode] = None
    delivery_available_scope_type: Optional[str] = None
