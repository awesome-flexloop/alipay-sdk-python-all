#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferDetail(AlipayModel):
    amount: Optional[str] = None
    memo: Optional[str] = None
    out_request_no: Optional[str] = None
    payee_inst_id: Optional[str] = None
    payee_name: Optional[str] = None
    payee_wallet_id: Optional[str] = None
