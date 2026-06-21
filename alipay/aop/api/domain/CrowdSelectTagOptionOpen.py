#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdSelectTagSubOptionOpen import CrowdSelectTagSubOptionOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdSelectTagOptionOpen(AlipayModel):
    children: Optional[List[CrowdSelectTagSubOptionOpen]] = None
    text: Optional[str] = None
    value: Optional[str] = None
