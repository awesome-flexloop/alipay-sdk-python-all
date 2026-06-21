#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserCertifyPayload import UserCertifyPayload
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasItapUserCertifyModel(AlipayModel):
    payload: Optional[List[UserCertifyPayload]] = None
    request_id: Optional[str] = None
    user_id: Optional[str] = None
