#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserOrgEntityInfoDTO(AlipayModel):
    company_flag: Optional[str] = None
    entity_name: Optional[str] = None
    exit_org_flag: Optional[str] = None
    exit_org_time: Optional[str] = None
    join_org_time: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    passport_id: Optional[str] = None
    role: Optional[str] = None
    root_id: Optional[str] = None
