#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentErrorLine(AlipayModel):
    correct_value: Optional[str] = None
    error_field: Optional[str] = None
    error_value: Optional[str] = None
