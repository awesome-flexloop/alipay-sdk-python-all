#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpCopyrightInfo import EpCopyrightInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCopyrightDataInfo(AlipayModel):
    hits: Optional[List[EpCopyrightInfo]] = None
    total: Optional[str] = None
