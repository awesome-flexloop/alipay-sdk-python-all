#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoyaltyDTO import RoyaltyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyaltyDetailDTO(AlipayModel):
    royalties: Optional[List[RoyaltyDTO]] = None
    stage_no: Optional[str] = None
