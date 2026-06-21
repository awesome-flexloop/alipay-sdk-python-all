#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaOpenAppRisktagQueryModel(AlipayModel):
    data_type: Optional[str] = None
    model: Optional[str] = None
    query: Optional[str] = None
