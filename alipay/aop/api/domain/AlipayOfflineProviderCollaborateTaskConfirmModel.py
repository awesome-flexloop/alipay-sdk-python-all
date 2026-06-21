#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateTaskConfirmModel(AlipayModel):
    biz_time: Optional[str] = None
    confirm_result: Optional[str] = None
    out_biz_no: Optional[str] = None
    task_no: Optional[str] = None
