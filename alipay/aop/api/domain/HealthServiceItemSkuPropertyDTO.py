#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthServiceItemSkuPropertyDTO(AlipayModel):
    sku_property_key_display: Optional[str] = None
    sku_property_value_display: Optional[str] = None
