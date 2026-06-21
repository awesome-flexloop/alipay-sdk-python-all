#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobworthAdapter(AlipayModel):
    age: Optional[str] = None
    city: Optional[str] = None
    edu_level: Optional[str] = None
    gender: Optional[str] = None
    recommend: Optional[str] = None
    skill_certificate: Optional[str] = None
