#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotVspOrgUserAddNotifyUserInfoRequest(AlipayModel):
    auth_code: Optional[str] = None
    ext: Optional[str] = None
    msg: Optional[str] = None
    state: Optional[str] = None
    vid: Optional[str] = None
