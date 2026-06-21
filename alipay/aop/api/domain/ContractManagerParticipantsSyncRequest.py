#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractManagerParticipantsSyncRequest(AlipayModel):
    name: Optional[str] = None
    open_ids: Optional[str] = None
    principal_name: Optional[str] = None
    principal_type: Optional[str] = None
    role: Optional[str] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
    user_ids: Optional[str] = None
