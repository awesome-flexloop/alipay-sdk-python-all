#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractsLoanAuthSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    auth_status: Optional[str] = None
    free_portion_grant_time: Optional[str] = None
    free_portion_used_time: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    sync_request_id: Optional[str] = None
