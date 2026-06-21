#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SolutionOpenApiVO(AlipayModel):
    solution_code: Optional[str] = None
    solution_name: Optional[str] = None
