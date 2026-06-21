#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskRankInfoCode(AlipayModel):
    code: Optional[str] = None
    contribution_degree: Optional[str] = None
    desc: Optional[str] = None
    model_name: Optional[str] = None
