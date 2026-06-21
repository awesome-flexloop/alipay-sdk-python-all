#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SymptomSubPart import SymptomSubPart
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SymptomPartInfo(AlipayModel):
    logo: Optional[str] = None
    name: Optional[str] = None
    order: Optional[str] = None
    sub_parts: Optional[List[SymptomSubPart]] = None
    symptoms: Optional[str] = None
