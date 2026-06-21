#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDataDistributeInfo(AlipayModel):
    not_distribute_reason: Optional[str] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
