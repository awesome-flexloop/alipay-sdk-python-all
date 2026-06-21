#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserConfirmPayload import UserConfirmPayload
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasItapUserConfirmModel(AlipayModel):
    payload: Optional[List[UserConfirmPayload]] = None
    request_id: Optional[str] = None
    user_id: Optional[str] = None
