#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DidMethodInfo(AlipayModel):
    sign_src: Optional[str] = None
    signature: Optional[str] = None
    vm: Optional[str] = None
