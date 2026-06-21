#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferAmount import TransferAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransactionRequest(AlipayModel):
    biz_extend_info: Optional[str] = None
    ref_transfer_id: Optional[str] = None
    settle_amount: Optional[TransferAmount] = None
