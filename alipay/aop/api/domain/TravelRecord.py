#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TravelRecord(AlipayModel):
    bus_exist: Optional[str] = None
    date: Optional[str] = None
    metro_exist: Optional[str] = None
