#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFChronicDisease(AlipayModel):
    chronic_desc: Optional[str] = None
    have_time: Optional[str] = None
    treatment: Optional[str] = None
    type: Optional[str] = None
