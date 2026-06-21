#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryRecord(AlipayModel):
    block_addr: Optional[str] = None
    block_height: Optional[str] = None
    corp_code: Optional[str] = None
    corp_name: Optional[str] = None
    notary_status: Optional[str] = None
    opr_cert_name: Optional[str] = None
    refuse_reason: Optional[str] = None
    sign_order: Optional[str] = None
    sign_time: Optional[str] = None
    sign_type_code: Optional[str] = None
    syn_time: Optional[str] = None
    tx_hash_code: Optional[str] = None
