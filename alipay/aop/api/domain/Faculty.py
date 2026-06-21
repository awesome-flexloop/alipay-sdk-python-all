#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Faculty(AlipayModel):
    faculty_id: Optional[str] = None
    faculty_name: Optional[str] = None
