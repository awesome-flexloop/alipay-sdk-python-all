#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirstFouth import RainyComplexTypesTheFirstFouth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFirstThree(AlipayModel):
    fouth_level: Optional[RainyComplexTypesTheFirstFouth] = None
    new_creat: Optional[str] = None
    test_a: Optional[str] = None
    test_b: Optional[str] = None
