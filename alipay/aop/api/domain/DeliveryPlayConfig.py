#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryFullSendConfig import DeliveryFullSendConfig
from alipay.aop.api.domain.DeliverySingleSendConfig import DeliverySingleSendConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryPlayConfig(AlipayModel):
    delivery_full_send_config: Optional[DeliveryFullSendConfig] = None
    delivery_single_send_config: Optional[DeliverySingleSendConfig] = None
