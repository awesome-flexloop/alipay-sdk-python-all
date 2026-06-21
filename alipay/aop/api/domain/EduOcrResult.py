#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduOcrResult(AlipayModel):
    edu_level: Optional[str] = None
    graduate_conclusion: Optional[str] = None
    major: Optional[str] = None
