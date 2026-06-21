#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeTreetoantoneRainystestSyncModel(AlipayModel):
    demo_boolean: Optional[str] = None
    demo_date: Optional[str] = None
    demo_num: Optional[str] = None
    demo_price: Optional[str] = None
    demo_ref_copy: Optional[RainyComplexTypesRefWeakFirst] = None
    demo_ref_fieldcopy: Optional[RainyComplexTypesRefWeakFirst] = None
    deno_ref: Optional[List[RainyComplexTypesTheFourth]] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
