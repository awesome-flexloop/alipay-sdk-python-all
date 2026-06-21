#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BlockChainAccountApiDO(AlipayModel):
    account_hash: Optional[str] = None
    account_index: Optional[str] = None
    account_name: Optional[str] = None
    account_status: Optional[str] = None
    balance: Optional[str] = None
    block_chain_id: Optional[str] = None
    block_hash: Optional[str] = None
    cid: Optional[str] = None
    create_time: Optional[str] = None
    parent_hash: Optional[str] = None
    transaction_hash: Optional[str] = None
