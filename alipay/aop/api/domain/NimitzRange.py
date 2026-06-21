#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzRange(AlipayModel):
    max: Optional[str] = None
    max_exclude: Optional[str] = None
    min: Optional[str] = None
    min_exclude: Optional[str] = None
