#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpLegalAssistInfo import EpLegalAssistInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpLegalAssistDataInfo(AlipayModel):
    hits: Optional[List[EpLegalAssistInfo]] = None
    total: Optional[str] = None
