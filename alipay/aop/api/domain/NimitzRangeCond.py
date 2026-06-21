#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NimitzRange import NimitzRange
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzRangeCond(AlipayModel):
    key: Optional[str] = None
    range: Optional[NimitzRange] = None
