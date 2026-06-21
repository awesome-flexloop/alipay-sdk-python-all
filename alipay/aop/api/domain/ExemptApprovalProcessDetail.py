#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExemptApprovalProcessDetail(AlipayModel):
    exempt_approval_process_state: Optional[str] = None
    exempt_approval_process_url: Optional[str] = None
