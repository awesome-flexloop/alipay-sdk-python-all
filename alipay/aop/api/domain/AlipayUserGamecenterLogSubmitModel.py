#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGamecenterLogSubmitModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    open_id: Optional[str] = None
    openapi_name: Optional[str] = None
    request_body: Optional[str] = None
