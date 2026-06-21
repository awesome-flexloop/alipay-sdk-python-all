#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberArchiveOpenApiInfoDTO(AlipayModel):
    age: Optional[str] = None
    archive_no: Optional[str] = None
    avatar: Optional[str] = None
    birthday: Optional[str] = None
    desensitization_id_number: Optional[str] = None
    desensitization_phone: Optional[str] = None
    desensitization_username: Optional[str] = None
    gender: Optional[str] = None
    id_number: Optional[str] = None
    id_type: Optional[str] = None
    phone: Optional[str] = None
    role_type: Optional[str] = None
    user_name: Optional[str] = None
