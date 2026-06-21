#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniResourceRecordNotifyModel(AlipayModel):
    author_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    params: Optional[str] = None
    site_id: Optional[str] = None
    source: Optional[str] = None
    taobao_id: Optional[str] = None
    taobao_nick: Optional[str] = None
