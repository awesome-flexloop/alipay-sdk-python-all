#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShieldDishList(AlipayModel):
    dish_id: Optional[str] = None
    ext_infos: Optional[str] = None
    num: Optional[str] = None
    sku_id: Optional[str] = None
