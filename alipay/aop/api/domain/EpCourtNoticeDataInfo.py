#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpCourtNoticeInfo import EpCourtNoticeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCourtNoticeDataInfo(AlipayModel):
    hits: Optional[List[EpCourtNoticeInfo]] = None
    total: Optional[str] = None
