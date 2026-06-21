#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstSigConfigInfo(AlipayModel):
    industry_code: Optional[str] = None
    value_factor: Optional[str] = None
    value_rank: Optional[str] = None
    value_sig: Optional[str] = None
