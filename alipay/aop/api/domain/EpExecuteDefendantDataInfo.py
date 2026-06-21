#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpExecuteDefendantInfo import EpExecuteDefendantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpExecuteDefendantDataInfo(AlipayModel):
    hits: Optional[List[EpExecuteDefendantInfo]] = None
    total: Optional[str] = None
