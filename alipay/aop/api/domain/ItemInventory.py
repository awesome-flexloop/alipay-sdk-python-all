#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemInventory(AlipayModel):
    ext_prop: Optional[str] = None
    external_item_id: Optional[str] = None
    inventory: Optional[str] = None
