#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsportalLoginencryptjwtQueryModel(AlipayModel):
    expiry_time: Optional[str] = None
    login_token: Optional[str] = None
