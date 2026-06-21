#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YunTaskWhiteUserDTO(AlipayModel):
    name: Optional[str] = None
    white_phone: Optional[str] = None
    white_type: Optional[str] = None
