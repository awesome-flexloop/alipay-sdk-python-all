#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StressRequestItem(AlipayModel):
    name: Optional[str] = None
    size: Optional[str] = None
    status: Optional[str] = None
    time: Optional[str] = None
    type: Optional[str] = None
