#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Kv import Kv
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockProductSyncModel(AlipayModel):
    extension: Optional[Kv] = None
    inventory_state: Optional[str] = None
    prod_code: Optional[str] = None
    prod_type: Optional[str] = None
    remain_inventory_amt: Optional[str] = None
    remain_inventory_num: Optional[str] = None
