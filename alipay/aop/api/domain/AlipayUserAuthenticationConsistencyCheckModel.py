#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAuthenticationConsistencyCheckModel(AlipayModel):
    biz_from: Optional[str] = None
    cert_code: Optional[str] = None
    cert_type: Optional[str] = None
    check_by_license: Optional[str] = None
    encrypt_code: Optional[str] = None
    ent_name: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_type: Optional[str] = None
