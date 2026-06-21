#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFifteen(AlipayModel):
    must_case: Optional[str] = None
    tc_case: Optional[str] = None
