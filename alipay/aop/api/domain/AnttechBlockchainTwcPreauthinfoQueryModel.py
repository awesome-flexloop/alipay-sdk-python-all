#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainTwcPreauthinfoQueryModel(AlipayModel):
    authno: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyeruid: Optional[str] = None
    seller_open_id: Optional[str] = None
    selleruid: Optional[str] = None
    totalamount: Optional[str] = None
