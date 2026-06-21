#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaytoolRequestDetail(AlipayModel):
    amount: Optional[str] = None
    payer_identity: Optional[UserIdentity] = None
    paytool_business_info: Optional[str] = None
    paytool_request_no: Optional[str] = None
    tool_code: Optional[str] = None
