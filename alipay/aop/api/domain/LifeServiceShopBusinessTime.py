#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceShopBusinessTime(AlipayModel):
    always_open: Optional[str] = None
    close_time: Optional[str] = None
    open_time: Optional[str] = None
    week_days: Optional[str] = None
