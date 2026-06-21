#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoyaltyDetailInfo import RoyaltyDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBatchTransferModel(AlipayModel):
    extend_params: Optional[str] = None
    out_request_no: Optional[str] = None
    royalty_parameters: Optional[List[RoyaltyDetailInfo]] = None
