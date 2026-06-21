#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepositFileList(AlipayModel):
    deposit_certify_url: Optional[str] = None
    file_hash: Optional[str] = None
    file_md_5: Optional[str] = None
    file_name: Optional[str] = None
    tx_hash: Optional[str] = None
