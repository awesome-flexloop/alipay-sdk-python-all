#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserStepcounterSyncModel(AlipayModel):
    age: Optional[str] = None
    calorie: Optional[str] = None
    count: Optional[str] = None
    data_provider: Optional[str] = None
    distance: Optional[str] = None
    height: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    time: Optional[str] = None
    time_zone: Optional[str] = None
    user_id: Optional[str] = None
    weight: Optional[str] = None
