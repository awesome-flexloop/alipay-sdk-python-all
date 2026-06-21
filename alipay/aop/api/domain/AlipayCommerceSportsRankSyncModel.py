#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RankMemberInfo import RankMemberInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsRankSyncModel(AlipayModel):
    out_ranking_id: Optional[str] = None
    rank_members: Optional[List[RankMemberInfo]] = None
    ranking_name: Optional[str] = None
