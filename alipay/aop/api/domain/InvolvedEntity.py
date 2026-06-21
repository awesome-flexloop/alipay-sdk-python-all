#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvolvedEntity(AlipayModel):
    code: Optional[str] = None
    code_type: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
