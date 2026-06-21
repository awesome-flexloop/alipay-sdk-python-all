#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneYfxAuditApplyModel(AlipayModel):
    app_key: Optional[str] = None
    claim_no: Optional[str] = None
    operator: Optional[str] = None
    policy_no: Optional[str] = None
    refuse_reason: Optional[str] = None
