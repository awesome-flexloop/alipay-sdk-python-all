#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiMatterMemberDTO(AlipayModel):
    matter_code: Optional[str] = None
    matter_type: Optional[str] = None
    member_id: Optional[str] = None
    member_role_enum: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    sub_matter_type: Optional[str] = None
    tenant: Optional[str] = None
