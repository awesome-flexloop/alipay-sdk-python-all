#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ManjiangTestab import ManjiangTestab
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskTechriskTtYOnlineModel(AlipayModel):
    s_openid: Optional[str] = None
    sss: Optional[str] = None
    sss_open_id: Optional[str] = None
    ssss: Optional[str] = None
    test_1: Optional[ManjiangTestab] = None
