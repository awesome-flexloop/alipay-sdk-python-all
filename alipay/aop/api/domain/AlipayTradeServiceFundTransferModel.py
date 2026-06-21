#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeServiceFundTransferModel(AlipayModel):
    amount: Optional[str] = None
    biz_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_open_id: Optional[str] = None
    payee_user_id: Optional[str] = None
    payer_open_id: Optional[str] = None
    payer_user_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
