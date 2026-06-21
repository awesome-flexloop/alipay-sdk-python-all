#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppBaseInfoResponse(AlipayModel):
    app_desc: Optional[str] = None
    app_name: Optional[str] = None
    app_type: Optional[str] = None
    logo_url: Optional[str] = None
    mini_app_id: Optional[str] = None
    oid: Optional[str] = None
    status: Optional[str] = None
