#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtUserInfoDTO(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    fix_buyer: Optional[str] = None
    identity_hash: Optional[str] = None
    min_age: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    need_check_info: Optional[str] = None
