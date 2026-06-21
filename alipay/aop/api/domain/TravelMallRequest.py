#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TravelMallRequest(AlipayModel):
    distance: Optional[str] = None
    mall_id: Optional[str] = None
