#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotIdentityOrgUserQueryApiResponse(AlipayModel):
    face_id: Optional[str] = None
    state: Optional[str] = None
    user_id: Optional[str] = None
