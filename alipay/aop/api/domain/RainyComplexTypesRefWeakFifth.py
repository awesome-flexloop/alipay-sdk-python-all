#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainysComplexTypeWeakRefFifth import RainysComplexTypeWeakRefFifth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesRefWeakFifth(AlipayModel):
    demo_case: Optional[str] = None
    demo_ref_list: Optional[List[RainysComplexTypeWeakRefFifth]] = None
