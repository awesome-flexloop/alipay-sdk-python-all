#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizedFamilyInfo(AlipayModel):
    user_cert_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_relation_type: Optional[str] = None
    username: Optional[str] = None
