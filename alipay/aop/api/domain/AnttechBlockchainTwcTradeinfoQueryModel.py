#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainTwcTradeinfoQueryModel(AlipayModel):
    buyer_open_id: Optional[str] = None
    buyeruid: Optional[str] = None
    seller_open_id: Optional[str] = None
    selleruid: Optional[str] = None
    tradefee: Optional[str] = None
    tradeid: Optional[str] = None
