#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignatoryStyle(AlipayModel):
    font: Optional[str] = None
    font_size: Optional[str] = None
    height: Optional[str] = None
    text_color: Optional[str] = None
    width: Optional[str] = None
