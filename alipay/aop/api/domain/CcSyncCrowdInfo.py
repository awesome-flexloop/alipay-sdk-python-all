#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CcCrowdOperations import CcCrowdOperations
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CcSyncCrowdInfo(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_code: Optional[str] = None
    operations: Optional[List[CcCrowdOperations]] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
