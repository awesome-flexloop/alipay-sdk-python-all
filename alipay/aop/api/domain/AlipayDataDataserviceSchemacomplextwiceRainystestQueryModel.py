#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypeRefWeakFirst import RainyComplexTypeRefWeakFirst
from alipay.aop.api.domain.RainyComplexTypeRefWeakSecond import RainyComplexTypeRefWeakSecond
from alipay.aop.api.domain.RainyComplexTypesTheSecond import RainyComplexTypesTheSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemacomplextwiceRainystestQueryModel(AlipayModel):
    demo_strong_complextype: Optional[RainyComplexTypesTheSecond] = None
    demo_weak_complextype: Optional[RainyComplexTypeRefWeakFirst] = None
    weak_complextype: Optional[RainyComplexTypeRefWeakSecond] = None
