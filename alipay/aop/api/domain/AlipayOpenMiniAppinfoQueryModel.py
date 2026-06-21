#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAppinfoQueryModel(AlipayModel):
    logon_id: Optional[str] = None
    open_app_type: Optional[str] = None
