#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemInventory import ItemInventory
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessItemInventoryExternalSyncModel(AlipayModel):
    inventories: Optional[List[ItemInventory]] = None
    request_id: Optional[str] = None
