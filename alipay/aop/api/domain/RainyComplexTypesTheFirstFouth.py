#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirst import RainyComplexTypesTheFirst
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFirstFouth(AlipayModel):
    fifth_level: Optional[RainyComplexTypesTheFirst] = None
    fouth_level_boolean: Optional[str] = None
    fouth_level_num: Optional[str] = None
    fouth_level_string: Optional[str] = None
    new_creat: Optional[str] = None
    test_a: Optional[str] = None
    test_b: Optional[str] = None
