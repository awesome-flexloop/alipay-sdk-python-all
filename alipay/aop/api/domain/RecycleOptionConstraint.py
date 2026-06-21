#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleOptionConstraint(AlipayModel):
    question_code: Optional[str] = None
    retain_options: Optional[str] = None
    selected_option_code: Optional[str] = None
