#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CheckPointVO(AlipayModel):
    is_pass: Optional[str] = None
    name: Optional[str] = None
