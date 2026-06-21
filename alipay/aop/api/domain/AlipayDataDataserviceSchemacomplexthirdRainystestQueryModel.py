#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.domain.RainyComplexTypesRefWeakSecond import RainyComplexTypesRefWeakSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemacomplexthirdRainystestQueryModel(AlipayModel):
    demo_new_strong: Optional[RainyComplexTypesRefWeakFirst] = None
    demo_new_weak: Optional[RainyComplexTypesRefWeakSecond] = None
