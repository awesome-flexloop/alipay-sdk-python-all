#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFourteen(AlipayModel):
    demo: Optional[str] = None
    demo_case: Optional[RainyComplexTypesRefWeakFirst] = None
    demo_empty: Optional[str] = None
    demo_other_value: Optional[str] = None
    open_id: Optional[str] = None
    weak_ref: Optional[List[RainyComplexTypesTheFourth]] = None
