#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SymptomSubPart(AlipayModel):
    logo: Optional[str] = None
    name: Optional[str] = None
    order: Optional[str] = None
    symptoms: Optional[str] = None
