#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserInfoAuthModel(AlipayModel):
    scopes: Optional[str] = None
    state: Optional[str] = None
