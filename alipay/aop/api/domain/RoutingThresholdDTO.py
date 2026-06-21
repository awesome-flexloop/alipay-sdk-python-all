#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoutingThresholdDTO(AlipayModel):
    offshore_to_onshore_bps: Optional[str] = None
    onshore_to_offshore_bps: Optional[str] = None
