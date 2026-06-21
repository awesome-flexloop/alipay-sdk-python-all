#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppAuditReasonMemo import MiniAppAuditReasonMemo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppAuditReason(AlipayModel):
    audit_images: Optional[str] = None
    memos: Optional[List[MiniAppAuditReasonMemo]] = None
