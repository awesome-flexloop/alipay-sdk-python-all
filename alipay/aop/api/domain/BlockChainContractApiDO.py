#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BlockChainContractApiDO(AlipayModel):
    abi: Optional[str] = None
    block_chain_id: Optional[str] = None
    block_hash: Optional[str] = None
    cid: Optional[str] = None
    code_hash: Optional[str] = None
    contract_hash: Optional[str] = None
    contract_timestamp: Optional[str] = None
    contract_version: Optional[str] = None
    data: Optional[str] = None
    ext: Optional[str] = None
    transaction_hash: Optional[str] = None
