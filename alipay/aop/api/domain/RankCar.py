#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RankCar(AlipayModel):
    car_id: Optional[str] = None
    car_name: Optional[str] = None
    data_name: Optional[str] = None
    data_value: Optional[str] = None
