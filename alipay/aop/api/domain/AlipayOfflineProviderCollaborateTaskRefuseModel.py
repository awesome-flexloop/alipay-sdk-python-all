#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateTaskRefuseModel(AlipayModel):
    biz_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    reason_code: Optional[str] = None
    task_no: Optional[str] = None
