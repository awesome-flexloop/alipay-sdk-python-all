#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomizeSyncDataResult(AlipayModel):
    request_id: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    result_status: Optional[str] = None
    sync_status: Optional[str] = None
