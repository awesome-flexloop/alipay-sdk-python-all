#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpBusinessCompetitionInfo import EpBusinessCompetitionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBusinessCompetitionDataInfo(AlipayModel):
    hits: Optional[List[EpBusinessCompetitionInfo]] = None
    total: Optional[str] = None
