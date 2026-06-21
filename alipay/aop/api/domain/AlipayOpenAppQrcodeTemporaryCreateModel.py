#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppQrcodeTemporaryCreateModel(AlipayModel):
    color: Optional[str] = None
    qrcode_type: Optional[str] = None
    query_param: Optional[str] = None
    timeout: Optional[str] = None
    url_param: Optional[str] = None
