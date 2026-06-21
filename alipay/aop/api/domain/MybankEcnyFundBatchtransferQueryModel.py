#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyFundBatchtransferQueryModel(AlipayModel):
    order_no: Optional[str] = None
    out_request_from: Optional[str] = None
    out_request_no: Optional[str] = None
    payer_wallet_id: Optional[str] = None
