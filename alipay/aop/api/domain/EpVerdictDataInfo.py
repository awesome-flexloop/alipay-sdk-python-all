#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpVerdictInfo import EpVerdictInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpVerdictDataInfo(AlipayModel):
    hits: Optional[List[EpVerdictInfo]] = None
    total: Optional[str] = None
