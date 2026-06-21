#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SlmCaseErrorInfo(AlipayModel):
    error_desc: Optional[str] = None
    error_format: Optional[str] = None
    error_info: Optional[str] = None
    error_type: Optional[str] = None
