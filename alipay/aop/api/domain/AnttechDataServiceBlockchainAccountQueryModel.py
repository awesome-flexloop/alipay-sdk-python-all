#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechDataServiceBlockchainAccountQueryModel(AlipayModel):
    account_hash: Optional[str] = None
    account_status: Optional[str] = None
    at_tenant_name: Optional[str] = None
    block_chain_id: Optional[str] = None
    block_hash: Optional[str] = None
    end_timestamp: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_timestamp: Optional[str] = None
