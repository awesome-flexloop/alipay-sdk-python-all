#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandWarehouseOrderSyncModel(AlipayModel):
    assign_item_id: Optional[str] = None
    new_warehouse_id: Optional[str] = None
    type: Optional[str] = None
