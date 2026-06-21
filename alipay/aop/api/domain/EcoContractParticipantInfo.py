#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoContractParticipantInfo(AlipayModel):
    delete_status: Optional[str] = None
    name: Optional[str] = None
    out_user_id: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
