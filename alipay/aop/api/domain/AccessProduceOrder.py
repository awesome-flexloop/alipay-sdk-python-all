#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessProduceOrder(AlipayModel):
    batch_id: Optional[str] = None
    produce_order_id: Optional[str] = None
    produce_quantity: Optional[str] = None
    stuff_attr_name: Optional[str] = None
    stuff_material: Optional[str] = None
    stuff_size: Optional[str] = None
    stuff_type: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
