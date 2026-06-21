#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsFacepayskinReceiveModel(AlipayModel):
    client_version: Optional[str] = None
    expire_date: Optional[str] = None
    open_id: Optional[str] = None
    skin_id: Optional[str] = None
    user_id: Optional[str] = None
