#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneAccountSyncModel(AlipayModel):
    biz_no: Optional[str] = None
    ep_cert_no: Optional[str] = None
    fail_reason: Optional[str] = None
    open_status: Optional[str] = None
    sync_content: Optional[str] = None
