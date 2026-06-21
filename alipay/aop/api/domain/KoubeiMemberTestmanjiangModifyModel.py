#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMemberTestmanjiangModifyModel(AlipayModel):
    json_test: Optional[str] = None
    sss_uid: Optional[str] = None
    sss_uid_openid: Optional[str] = None
