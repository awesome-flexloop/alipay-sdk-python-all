#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarbonjusticeLowcarbonbehaviorQueryModel(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    scene: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
