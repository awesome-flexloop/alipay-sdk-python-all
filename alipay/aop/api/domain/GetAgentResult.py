#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Doctor import Doctor
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GetAgentResult(AlipayModel):
    doctor: Optional[Doctor] = None
    operation_status: Optional[str] = None
    operation_status_description: Optional[str] = None
