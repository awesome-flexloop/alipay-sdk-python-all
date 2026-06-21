#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AreaCode(AlipayModel):
    area_type: Optional[str] = None
    code: Optional[str] = None
