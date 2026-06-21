#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOption(AlipayModel):
    coverage: Optional[str] = None
    coverage_text: Optional[str] = None
