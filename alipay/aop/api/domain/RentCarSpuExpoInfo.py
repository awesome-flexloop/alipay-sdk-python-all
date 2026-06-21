#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarSpuExpoInfo(AlipayModel):
    car_type: Optional[str] = None
    city_name: Optional[str] = None
    expo_rank: Optional[str] = None
    order_rank: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
    veh_name: Optional[str] = None
