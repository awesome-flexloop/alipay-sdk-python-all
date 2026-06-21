#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainysComplexRefSeventh(AlipayModel):
    case_1: Optional[str] = None
    case_2: Optional[str] = None
    demo_case: Optional[str] = None
    open_id: Optional[str] = None
