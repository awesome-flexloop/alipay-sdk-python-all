#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestGraySendModel(AlipayModel):
    oid: Optional[str] = None
    pid: Optional[str] = None
    tid: Optional[str] = None
