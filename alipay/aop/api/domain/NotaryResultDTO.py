#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NotaryResultDTO(AlipayModel):
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    status: Optional[str] = None
    sync_chain_time: Optional[str] = None
    tx_hash: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
