#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryConfig(AlipayModel):
    activity_id: Optional[str] = None
    booth_code: Optional[str] = None
    channel: Optional[str] = None
