#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NbInput(AlipayModel):
    label: Optional[str] = None
    max_length: Optional[str] = None
    options: Optional[str] = None
    required: Optional[str] = None
    type: Optional[str] = None
    variable: Optional[str] = None
    weight: Optional[str] = None
