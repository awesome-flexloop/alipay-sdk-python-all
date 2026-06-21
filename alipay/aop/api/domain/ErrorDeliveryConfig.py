#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryConfig import DeliveryConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorDeliveryConfig(AlipayModel):
    delivery_config: Optional[DeliveryConfig] = None
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
