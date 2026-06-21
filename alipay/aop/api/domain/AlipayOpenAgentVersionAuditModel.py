#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAgentVersionAuditModel(AlipayModel):
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    bundle_ids: Optional[str] = None
