#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExceptionInfo(AlipayModel):
    exp_code: Optional[str] = None
    exp_time: Optional[str] = None
