#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskComplaintReplySendModel(AlipayModel):
    complaint_id: Optional[str] = None
    record_id: Optional[str] = None
    reply_content: Optional[str] = None
