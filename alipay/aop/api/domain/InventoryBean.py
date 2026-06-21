#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InventoryBean(AlipayModel):
    inventory: Optional[str] = None
    inventory_id: Optional[str] = None
    inventory_remain: Optional[str] = None
