#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SecuUserList(AlipayModel):
    agreement_no: Optional[str] = None
    avatar_url: Optional[str] = None
    gender: Optional[str] = None
    motto: Optional[str] = None
    nick_name: Optional[str] = None
