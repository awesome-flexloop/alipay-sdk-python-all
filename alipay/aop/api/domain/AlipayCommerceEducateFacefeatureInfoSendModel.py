#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacefeatureInfoSendModel(AlipayModel):
    alg_version: Optional[str] = None
    biz_code: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[str] = None
    isv_name: Optional[str] = None
    school_stdcode: Optional[str] = None
    user_ids: Optional[str] = None
