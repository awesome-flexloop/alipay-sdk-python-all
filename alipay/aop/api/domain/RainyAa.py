#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyAaA import RainyAaA
from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyAa(AlipayModel):
    object_weak: Optional[RainyAaA] = None
    ref_strong: Optional[RainyComplexTypesRefWeakFirst] = None
