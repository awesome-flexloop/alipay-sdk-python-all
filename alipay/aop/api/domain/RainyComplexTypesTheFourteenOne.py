#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFourteenOne(AlipayModel):
    open_id: Optional[str] = None
    weak_ref: Optional[List[RainyComplexTypesTheFourth]] = None
