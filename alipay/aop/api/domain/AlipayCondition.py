#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCondition(AlipayModel):
    field_code: Optional[str] = None
    field_operator_type: Optional[str] = None
    value: Optional[str] = None
