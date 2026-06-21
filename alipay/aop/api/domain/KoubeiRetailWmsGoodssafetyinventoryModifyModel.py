#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsSafetyInventory import GoodsSafetyInventory
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsGoodssafetyinventoryModifyModel(AlipayModel):
    goods_safety_inventorys: Optional[List[GoodsSafetyInventory]] = None
