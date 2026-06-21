#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinFrameworkDetail(AlipayModel):
    code: Optional[str] = None
    evaluation_standard: Optional[str] = None
    expert_knowledge: Optional[str] = None
    expression_requirements: Optional[str] = None
    interpretation_thoughts: Optional[str] = None
    introduction: Optional[str] = None
    name: Optional[str] = None
    plan: Optional[str] = None
    sort: Optional[str] = None
