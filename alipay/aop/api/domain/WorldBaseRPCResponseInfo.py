#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WorldErrorIndicator import WorldErrorIndicator
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorldBaseRPCResponseInfo(AlipayModel):
    error_indicator: Optional[WorldErrorIndicator] = None
    ext_info: Optional[str] = None
    success: Optional[str] = None
    time: Optional[str] = None
