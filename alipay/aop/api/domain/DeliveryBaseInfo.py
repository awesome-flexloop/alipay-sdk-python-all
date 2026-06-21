#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryMaterial import DeliveryMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryBaseInfo(AlipayModel):
    delivery_begin_time: Optional[str] = None
    delivery_end_time: Optional[str] = None
    delivery_material: Optional[DeliveryMaterial] = None
    delivery_name: Optional[str] = None
