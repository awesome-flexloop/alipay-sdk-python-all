#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesRefWeakFirst(AlipayModel):
    schema_param_boolean: Optional[str] = None
    schema_param_num: Optional[str] = None
    schema_param_string: Optional[str] = None
