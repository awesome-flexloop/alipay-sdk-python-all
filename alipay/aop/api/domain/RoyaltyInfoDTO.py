#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RoyaltyDetailInfoDTO import RoyaltyDetailInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyInfoDTO(AlipayModel):
    royalty_detail_infos: Optional[RoyaltyDetailInfoDTO] = None
    royalty_type: Optional[str] = None
