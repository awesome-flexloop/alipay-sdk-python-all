#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryContentConfig import DeliveryContentConfig
from alipay.aop.api.domain.DeliveryContentInfo import DeliveryContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliverySingleSendConfig(AlipayModel):
    delivery_content_config: Optional[DeliveryContentConfig] = None
    delivery_content_info: Optional[DeliveryContentInfo] = None
