#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSettleEfundUnfreezeModel(AlipayModel):
    amount: Optional[str] = None
    extend_params: Optional[str] = None
    memo: Optional[str] = None
    out_request_no: Optional[str] = None
    seller_open_id: Optional[str] = None
    seller_user_id: Optional[str] = None
    settle_biz_type: Optional[str] = None
