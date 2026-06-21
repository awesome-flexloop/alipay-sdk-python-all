#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsportalEnterpriseuserCreateormodifyModel(AlipayModel):
    account: Optional[str] = None
    mobile: Optional[str] = None
    operate: Optional[str] = None
    real_name: Optional[str] = None
    role_code: Optional[str] = None
