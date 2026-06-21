#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechDataCollectBlockchainSyncModel(AlipayModel):
    account_data: Optional[str] = None
    block_chain_id: Optional[str] = None
    contract_data: Optional[str] = None
    end_height: Optional[str] = None
    start_height: Optional[str] = None
    transaction_data: Optional[str] = None
