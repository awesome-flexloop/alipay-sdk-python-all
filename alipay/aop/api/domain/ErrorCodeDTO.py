#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorCodeDTO(AlipayModel):
    description: Optional[str] = None
    error_code: Optional[str] = None
    solution: Optional[str] = None
