#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountOperatorLogonpasswordVerifyModel(AlipayModel):
    biz_code: Optional[str] = None
    operator_logon_id: Optional[str] = None
    operator_logon_pwd: Optional[str] = None
