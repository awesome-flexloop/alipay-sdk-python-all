#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RankingDetailInfo import RankingDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointRankingInfo(AlipayModel):
    current_ranking: Optional[str] = None
    ranking_list: Optional[List[RankingDetailInfo]] = None
    total: Optional[str] = None
