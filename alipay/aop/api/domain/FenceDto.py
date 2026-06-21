#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GpsInfo import GpsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FenceDto(AlipayModel):
    coordinates: Optional[List[GpsInfo]] = None
    properties: Optional[str] = None
