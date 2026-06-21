#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpOweTaxInfo import EpOweTaxInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpOweTaxDataInfo(AlipayModel):
    hits: Optional[List[EpOweTaxInfo]] = None
    total: Optional[str] = None
