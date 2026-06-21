#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnitTraffic(AlipayModel):
    crowd_id: Optional[str] = None
    crowd_percent: Optional[str] = None
    id_range: Optional[str] = None
    unit_key: Optional[str] = None
