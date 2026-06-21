#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoyaltyDetailInfos import RoyaltyDetailInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyInfo(AlipayModel):
    royalty_detail_infos: Optional[List[RoyaltyDetailInfos]] = None
    royalty_type: Optional[str] = None
