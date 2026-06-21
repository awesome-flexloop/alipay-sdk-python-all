#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Condition(AlipayModel):
    field_name: Optional[str] = None
    field_value: Optional[str] = None
    operator: Optional[str] = None
