#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduCheckInRuleConfigExt(AlipayModel):
    end_minutes: Optional[str] = None
    end_type: Optional[str] = None
    start_minutes: Optional[str] = None
    start_type: Optional[str] = None
