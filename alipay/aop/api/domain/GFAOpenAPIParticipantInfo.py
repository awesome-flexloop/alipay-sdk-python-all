#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIParticipantInfo(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    inst_code: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_id_type: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    properties: Optional[str] = None
