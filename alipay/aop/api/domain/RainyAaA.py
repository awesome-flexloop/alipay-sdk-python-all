#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyWeakRefFourth import RainyWeakRefFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyAaA(AlipayModel):
    ref_weak: Optional[RainyWeakRefFourth] = None
