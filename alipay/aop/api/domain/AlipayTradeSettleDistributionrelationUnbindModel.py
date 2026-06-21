#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantRelationEntity import MerchantRelationEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSettleDistributionrelationUnbindModel(AlipayModel):
    out_request_no: Optional[str] = None
    receiver_list: Optional[List[MerchantRelationEntity]] = None
    scene: Optional[str] = None
