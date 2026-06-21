#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliverySingleMaterial import DeliverySingleMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryMaterial(AlipayModel):
    delivery_single_material: Optional[DeliverySingleMaterial] = None
    material_id_list: Optional[str] = None
