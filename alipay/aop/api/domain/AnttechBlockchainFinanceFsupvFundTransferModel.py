#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceFsupvFundTransferModel(AlipayModel):
    fund_supv_task_id: Optional[str] = None
    request_no: Optional[str] = None
    transfer_amount: Optional[str] = None
    unfreeze_balance_flag: Optional[str] = None
