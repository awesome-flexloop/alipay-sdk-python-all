#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSdnDTO(AlipayModel):
    c: Optional[str] = None
    cn: Optional[str] = None
    o: Optional[str] = None
    ou: Optional[str] = None
    telephone_number: Optional[str] = None
