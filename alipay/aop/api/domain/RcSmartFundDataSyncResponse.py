#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomizeSyncDataResult import CustomizeSyncDataResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcSmartFundDataSyncResponse(AlipayModel):
    data: Optional[CustomizeSyncDataResult] = None
    message: Optional[str] = None
    result_code: Optional[str] = None
    success: Optional[str] = None
