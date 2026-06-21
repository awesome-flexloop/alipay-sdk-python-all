#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFourteen import RainyComplexTypesTheFourteen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceTreeapifourteenRainystestQueryModel(AlipayModel):
    req_copy_weak_ref: Optional[RainyComplexTypesTheFourteen] = None
    req_field_weak_ref: Optional[RainyComplexTypesTheFourteen] = None
