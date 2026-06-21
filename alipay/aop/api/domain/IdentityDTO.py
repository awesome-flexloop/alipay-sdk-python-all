#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdentityDTO(AlipayModel):
    agent: Optional[str] = None
    agent_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    legal_person: Optional[str] = None
    legal_person_id: Optional[str] = None
    mobile_no: Optional[str] = None
    user_type: Optional[str] = None
