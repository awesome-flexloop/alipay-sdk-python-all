#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserIdentityExt(AlipayModel):
    account_issue_entity_id: Optional[str] = None
    account_issue_entity_name: Optional[str] = None
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    ext_info: Optional[str] = None
    inst_uuid: Optional[str] = None
    inst_uuid_type: Optional[str] = None
    member_id: Optional[str] = None
    member_name: Optional[str] = None
