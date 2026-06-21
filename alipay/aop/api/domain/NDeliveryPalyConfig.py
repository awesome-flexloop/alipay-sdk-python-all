#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NDeliveryContentInfo import NDeliveryContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryPalyConfig(AlipayModel):
    n_delivery_content_info: Optional[NDeliveryContentInfo] = None
    n_delivery_send_mode: Optional[str] = None
