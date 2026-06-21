#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDeliveryContentInfo import IotDeliveryContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDeliveryPlayConfig(AlipayModel):
    delivery_content_info: Optional[IotDeliveryContentInfo] = None
