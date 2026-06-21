#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JsonOpenidTest(AlipayModel):
    jsonuid: Optional[str] = None
    openid: Optional[str] = None
    uid: Optional[str] = None
