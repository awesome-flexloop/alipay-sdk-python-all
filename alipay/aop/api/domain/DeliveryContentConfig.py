#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliverySendGuide import DeliverySendGuide
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryContentConfig(AlipayModel):
    delivery_send_guide: Optional[DeliverySendGuide] = None
