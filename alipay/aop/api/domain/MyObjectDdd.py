#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MyObjectDdd(AlipayModel):
    item: Optional[str] = None
    param: Optional[str] = None
