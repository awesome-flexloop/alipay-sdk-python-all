#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcPayRestriction(AlipayModel):
    category: Optional[str] = None
    ranges: Optional[str] = None
