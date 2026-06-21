#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceOnlinetestRainyQueryModel(AlipayModel):
    a_test_a: Optional[str] = None
    demo_case: Optional[str] = None
