#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WelfareAuthExtReq import WelfareAuthExtReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtWelfareSupplierauthQueryModel(AlipayModel):
    api_key: Optional[str] = None
    emp_sid: Optional[str] = None
    ext_info: Optional[WelfareAuthExtReq] = None
    login_id: Optional[str] = None
    scene: Optional[str] = None
