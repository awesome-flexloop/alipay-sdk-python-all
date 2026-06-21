#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataAmlassetBatchqueryModel(AlipayModel):
    asset_type: Optional[str] = None
    client: Optional[str] = None
    lid: Optional[str] = None
    open_ids: Optional[str] = None
    uids: Optional[str] = None
