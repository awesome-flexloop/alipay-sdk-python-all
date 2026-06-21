#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryConfig import DeliveryConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SuccessDeliveryConfig(AlipayModel):
    delivery_config: Optional[DeliveryConfig] = None
