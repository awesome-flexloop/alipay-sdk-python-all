#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticInfo(AlipayModel):
    channel: Optional[str] = None
    detail: Optional[str] = None
    logistic_id: Optional[str] = None
    ship_area: Optional[str] = None
    ship_period: Optional[str] = None
    status: Optional[str] = None
    stop_update_time: Optional[str] = None
