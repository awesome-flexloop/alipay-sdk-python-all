#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalOnlinePayAuthInfo(AlipayModel):
    auth_no: Optional[str] = None
    auth_stas: Optional[str] = None
    auth_time: Optional[str] = None
    auth_url: Optional[str] = None
    chnl_sign_data: Optional[str] = None
    oc_token: Optional[str] = None
    org_sign_data: Optional[str] = None
    req_biz_no: Optional[str] = None
