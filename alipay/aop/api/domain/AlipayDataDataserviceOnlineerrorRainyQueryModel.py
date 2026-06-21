#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirst import RainyComplexTypesTheFirst
from alipay.aop.api.domain.RainyComplexTypesTheSecond import RainyComplexTypesTheSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceOnlineerrorRainyQueryModel(AlipayModel):
    complex_type_twice: Optional[RainyComplexTypesTheSecond] = None
    test_case_complex_input: Optional[RainyComplexTypesTheFirst] = None
    test_case_is_must_input: Optional[str] = None
