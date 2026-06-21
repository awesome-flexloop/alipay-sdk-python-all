#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpRatioInfo(AlipayModel):
    crn: Optional[str] = None
    name: Optional[str] = None
    ratio: Optional[str] = None
