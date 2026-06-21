#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryTargetRegion(AlipayModel):
    region_code: Optional[str] = None
    region_name: Optional[str] = None
    region_type: Optional[str] = None
