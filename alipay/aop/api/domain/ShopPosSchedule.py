#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopPosSchedule(AlipayModel):
    end_time: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    sort: Optional[str] = None
    start_time: Optional[str] = None
