#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsPos import GoodsPos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WeightFloor(AlipayModel):
    floor_id: Optional[str] = None
    goods_list: Optional[List[GoodsPos]] = None
