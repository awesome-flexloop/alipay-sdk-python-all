#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Institution(AlipayModel):
    code: Optional[str] = None
    name: Optional[str] = None
    root_code: Optional[str] = None
    root_name: Optional[str] = None
