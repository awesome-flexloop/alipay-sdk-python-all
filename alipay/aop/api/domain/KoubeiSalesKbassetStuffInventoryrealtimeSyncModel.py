#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InventoryItem import InventoryItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffInventoryrealtimeSyncModel(AlipayModel):
    ext_info: Optional[str] = None
    inventory_time: Optional[str] = None
    items: Optional[List[InventoryItem]] = None
