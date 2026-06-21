#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsState(AlipayModel):
    algorithm_goods_id: Optional[str] = None
    floor: Optional[str] = None
    left_loc: Optional[str] = None
