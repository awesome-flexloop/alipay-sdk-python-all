#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BlockChainTransactionApiDO(AlipayModel):
    block_chain_id: Optional[str] = None
    block_hash: Optional[str] = None
    block_height: Optional[str] = None
    cid: Optional[str] = None
    from_account: Optional[str] = None
    gas_used: Optional[str] = None
    to_account: Optional[str] = None
    transaction_hash: Optional[str] = None
    transaction_timestamp: Optional[str] = None
    transaction_type: Optional[str] = None
    value: Optional[str] = None
