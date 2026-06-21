#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAppPageRes(AlipayModel):
    desc: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_type: Optional[str] = None
    url: Optional[str] = None
