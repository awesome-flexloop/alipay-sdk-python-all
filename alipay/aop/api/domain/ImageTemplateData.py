#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageTemplateData(AlipayModel):
    h: Optional[str] = None
    i: Optional[str] = None
    s: Optional[str] = None
    w: Optional[str] = None
