#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsBrandPlanIntro(AlipayModel):
    description: Optional[str] = None
    end_time: Optional[str] = None
    name: Optional[str] = None
    start_time: Optional[str] = None
