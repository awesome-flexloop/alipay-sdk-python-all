#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FencePoint import FencePoint
from alipay.aop.api.domain.OrderPoint import OrderPoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Fence(AlipayModel):
    grid_id: Optional[str] = None
    hex_id: Optional[str] = None
    his_order: Optional[List[OrderPoint]] = None
    order_count: Optional[str] = None
    points: Optional[List[FencePoint]] = None
    rank: Optional[str] = None
