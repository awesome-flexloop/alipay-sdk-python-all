#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntsportsCurrentpathQueryModel(AlipayModel):
    day: Optional[str] = None
    open_id: Optional[str] = None
    path_scene: Optional[str] = None
    path_station_code: Optional[str] = None
    path_station_name: Optional[str] = None
    time_zone: Optional[str] = None
    user_id: Optional[str] = None
