#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AiOcrTableContext(AlipayModel):
    ex: Optional[str] = None
    ey: Optional[str] = None
    height: Optional[str] = None
    sx: Optional[str] = None
    sy: Optional[str] = None
    text: Optional[str] = None
    type: Optional[str] = None
    width: Optional[str] = None
