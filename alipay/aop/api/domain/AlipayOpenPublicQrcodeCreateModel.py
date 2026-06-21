#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CodeInfo import CodeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicQrcodeCreateModel(AlipayModel):
    code_info: Optional[CodeInfo] = None
    code_type: Optional[str] = None
    expire_second: Optional[str] = None
    show_logo: Optional[str] = None
