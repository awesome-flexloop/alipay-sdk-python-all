#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaAuthInfoAuthqueryModel(AlipayModel):
    auth_category: Optional[str] = None
    identity_param: Optional[str] = None
    identity_type: Optional[str] = None
