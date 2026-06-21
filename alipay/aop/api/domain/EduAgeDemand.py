#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduAgeDemand(AlipayModel):
    age_end: Optional[str] = None
    age_start: Optional[str] = None
