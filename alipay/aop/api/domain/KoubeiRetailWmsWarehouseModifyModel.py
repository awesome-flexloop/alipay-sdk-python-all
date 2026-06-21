#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsWarehouseModifyModel(AlipayModel):
    ext_info: Optional[str] = None
    safety_inventory_switch: Optional[str] = None
    warehouse_code: Optional[str] = None
