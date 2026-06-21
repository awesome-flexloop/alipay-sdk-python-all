#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoyaltyEntity import RoyaltyEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRoyaltyRelationUnbindModel(AlipayModel):
    out_request_no: Optional[str] = None
    receiver_list: Optional[List[RoyaltyEntity]] = None
