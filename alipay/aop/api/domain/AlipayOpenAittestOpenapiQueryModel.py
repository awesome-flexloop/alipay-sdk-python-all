#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAittestOpenapiQueryModel(AlipayModel):
    ait_test_demo: Optional[str] = None
    ait_test_field: Optional[str] = None
    ait_test_value: Optional[str] = None
