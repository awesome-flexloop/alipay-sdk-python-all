#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FixProblemDTO(AlipayModel):
    id: Optional[str] = None
    problem_level_1: Optional[str] = None
    problem_level_2: Optional[str] = None
    problem_level_3: Optional[str] = None
