#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceContext(AlipayModel):
    client_ip: Optional[str] = None
    client_pcidguid: Optional[str] = None
    open_id: Optional[str] = None
    server_name: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
