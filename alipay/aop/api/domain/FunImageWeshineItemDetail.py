#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FunImageWeshineItemDetail(AlipayModel):
    gif: Optional[str] = None
    h: Optional[str] = None
    w: Optional[str] = None
    webp: Optional[str] = None
