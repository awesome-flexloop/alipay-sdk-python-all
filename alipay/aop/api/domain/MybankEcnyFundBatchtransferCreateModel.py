#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransferDetail import TransferDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyFundBatchtransferCreateModel(AlipayModel):
    memo: Optional[str] = None
    out_request_from: Optional[str] = None
    out_request_no: Optional[str] = None
    payer_name: Optional[str] = None
    payer_wallet_id: Optional[str] = None
    total_amount: Optional[str] = None
    total_num: Optional[str] = None
    transfer_detail_list: Optional[List[TransferDetail]] = None
    transfer_purpose: Optional[str] = None
