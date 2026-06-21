#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantMemberwalletBalancedetailsQueryModel(AlipayModel):
    end_time: Optional[str] = None
    member_wallet_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    wallet_id: Optional[str] = None
