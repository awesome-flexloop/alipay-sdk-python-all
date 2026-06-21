#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeMaterial(AlipayModel):
    key: Optional[str] = None
    native_flag: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    value: Optional[str] = None
