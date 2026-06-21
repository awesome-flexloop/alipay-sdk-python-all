#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppxVersionConfigVo(AlipayModel):
    id: Optional[str] = None
    proportion: Optional[str] = None
    ver: Optional[str] = None
