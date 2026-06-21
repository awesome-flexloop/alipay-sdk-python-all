#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RoboPoint import RoboPoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboRoutingPoint(AlipayModel):
    point: Optional[RoboPoint] = None
