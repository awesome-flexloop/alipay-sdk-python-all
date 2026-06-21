#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishAreaFreeInfo(AlipayModel):
    area_id: Optional[str] = None
    count: Optional[str] = None
    dish_id: Optional[str] = None
    dish_sku_id: Optional[str] = None
    status: Optional[str] = None
