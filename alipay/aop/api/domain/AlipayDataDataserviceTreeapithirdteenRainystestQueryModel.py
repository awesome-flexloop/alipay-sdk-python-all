#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheThirteen import RainyComplexTypesTheThirteen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceTreeapithirdteenRainystestQueryModel(AlipayModel):
    req_ref_strong: Optional[RainyComplexTypesTheThirteen] = None
