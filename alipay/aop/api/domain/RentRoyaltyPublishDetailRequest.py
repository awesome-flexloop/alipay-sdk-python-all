#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoyaltyInfoRequest import RoyaltyInfoRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyaltyPublishDetailRequest(AlipayModel):
    royalty_info: Optional[List[RoyaltyInfoRequest]] = None
    stage_no: Optional[str] = None
