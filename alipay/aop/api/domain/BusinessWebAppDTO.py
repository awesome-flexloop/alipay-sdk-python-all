#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessWebAppDTO(AlipayModel):
    account: Optional[str] = None
    app_status: Optional[str] = None
    app_type: Optional[str] = None
    ext_pictures: Optional[str] = None
    icp_auth_pic: Optional[str] = None
    icp_licence_pic: Optional[str] = None
    memo: Optional[str] = None
    password: Optional[str] = None
    screenshot: Optional[str] = None
    url: Optional[str] = None
