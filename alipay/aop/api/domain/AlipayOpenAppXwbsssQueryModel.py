#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppXwbsssQueryModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    effect_date: Optional[str] = None
