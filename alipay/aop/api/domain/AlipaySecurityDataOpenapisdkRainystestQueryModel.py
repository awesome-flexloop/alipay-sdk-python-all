#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirst import RainyComplexTypesTheFirst
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataOpenapisdkRainystestQueryModel(AlipayModel):
    input_param_01: Optional[str] = None
    ref_params: Optional[RainyComplexTypesTheFirst] = None
