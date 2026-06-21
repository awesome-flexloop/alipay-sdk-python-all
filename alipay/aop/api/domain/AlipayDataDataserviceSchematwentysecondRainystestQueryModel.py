#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesRefWeakFourth import RainyComplexTypesRefWeakFourth
from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchematwentysecondRainystestQueryModel(AlipayModel):
    demo_boolean: Optional[str] = None
    demo_case: Optional[str] = None
    demo_date: Optional[str] = None
    demo_num: Optional[str] = None
    demo_price: Optional[str] = None
    demo_string: Optional[str] = None
    first_wink_ref: Optional[RainyComplexTypesRefWeakFourth] = None
    firstlevel_ref: Optional[RainyComplexTypesTheFourth] = None
    firstlevel_string_1: Optional[str] = None
    firstlevel_string_1_open_id: Optional[str] = None
    firstlevel_string_2: Optional[str] = None
    firstlevel_string_2_open_id: Optional[str] = None
