#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Dialogue(AlipayModel):
    begin: Optional[str] = None
    end: Optional[str] = None
    pid: Optional[str] = None
    role: Optional[str] = None
    text: Optional[str] = None
