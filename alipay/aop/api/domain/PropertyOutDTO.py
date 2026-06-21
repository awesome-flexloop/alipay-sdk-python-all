#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PropertyOutDTO(AlipayModel):
    disabled: Optional[str] = None
    required: Optional[str] = None
    show: Optional[str] = None
