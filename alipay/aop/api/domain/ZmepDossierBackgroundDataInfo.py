#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepDossierBackgroundInfo import ZmepDossierBackgroundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepDossierBackgroundDataInfo(AlipayModel):
    hits: Optional[List[ZmepDossierBackgroundInfo]] = None
    total: Optional[str] = None
