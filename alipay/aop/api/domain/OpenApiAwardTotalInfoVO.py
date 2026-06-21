#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAwardInfo import OpenApiAwardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiAwardTotalInfoVO(AlipayModel):
    invitee_info: Optional[OpenApiAwardInfo] = None
    inviter_info: Optional[OpenApiAwardInfo] = None
