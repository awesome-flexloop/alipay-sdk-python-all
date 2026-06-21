#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpLitigationNoticeInfo import EpLitigationNoticeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpLitigationNoticeDataInfo(AlipayModel):
    hits: Optional[List[EpLitigationNoticeInfo]] = None
    total: Optional[str] = None
