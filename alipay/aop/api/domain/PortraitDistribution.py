#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitDistribution(AlipayModel):
    key: Optional[str] = None
    number: Optional[str] = None
    ratio: Optional[str] = None
