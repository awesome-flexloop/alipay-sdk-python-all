#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusLocation(AlipayModel):
    lat: Optional[str] = None
    lng: Optional[str] = None
