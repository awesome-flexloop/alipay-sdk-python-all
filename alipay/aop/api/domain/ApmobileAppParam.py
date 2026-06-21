#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppParam(AlipayModel):
    file_id: Optional[str] = None
    privacy_policy_content: Optional[str] = None
    privacy_policy_url: Optional[str] = None
