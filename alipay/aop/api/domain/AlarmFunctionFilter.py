#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmFunctionFilter(AlipayModel):
    filter_type: Optional[str] = None
    functions: Optional[str] = None
