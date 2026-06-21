#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InfoSecAnalyzeSyncContent import InfoSecAnalyzeSyncContent
from alipay.aop.api.domain.SaaSInvoker import SaaSInvoker
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskContentAnalyzeSyncModel(AlipayModel):
    channel: Optional[str] = None
    ext_info: Optional[str] = None
    invoker: Optional[SaaSInvoker] = None
    req_msg_id: Optional[str] = None
    request: Optional[InfoSecAnalyzeSyncContent] = None
    service_name: Optional[str] = None
