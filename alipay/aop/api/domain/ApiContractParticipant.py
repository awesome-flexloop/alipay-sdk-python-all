#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiContractParticipant(AlipayModel):
    biz_principal_id: Optional[str] = None
    biz_principal_type: Optional[str] = None
    participant_type: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
