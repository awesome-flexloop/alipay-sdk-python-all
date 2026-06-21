#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FmBindFmVO(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    gender: Optional[str] = None
    nick_name: Optional[str] = None
    relation_type: Optional[str] = None
    user_real_name: Optional[str] = None
