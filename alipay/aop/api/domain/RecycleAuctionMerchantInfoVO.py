#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAuctionMerchantInfoVO(AlipayModel):
    auction_merchant_name: Optional[str] = None
    auction_merchant_no: Optional[str] = None
    auction_merchant_pid: Optional[str] = None
