#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagDistDTO(AlipayModel):
    date_format: Optional[str] = None
    display_name: Optional[str] = None
    max: Optional[str] = None
    mix: Optional[str] = None
    value: Optional[str] = None
