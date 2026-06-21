#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MTimeControlInfo(AlipayModel):
    time_dimension_type: Optional[str] = None
    times: Optional[str] = None
    values: Optional[str] = None
