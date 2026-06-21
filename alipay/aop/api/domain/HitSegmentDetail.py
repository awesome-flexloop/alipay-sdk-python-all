#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HitSegmentMetaDetail import HitSegmentMetaDetail
from alipay.aop.api.domain.HitSegmentScoreDetail import HitSegmentScoreDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HitSegmentDetail(AlipayModel):
    content: Optional[str] = None
    meta: Optional[HitSegmentMetaDetail] = None
    score: Optional[HitSegmentScoreDetail] = None
