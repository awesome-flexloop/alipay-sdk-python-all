#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirstTwo import RainyComplexTypesTheFirstTwo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserInfoDemo(AlipayModel):
    second_level: Optional[RainyComplexTypesTheFirstTwo] = None
