#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenidComplex(AlipayModel):
    json_string: Optional[str] = None
    open_id_list: Optional[str] = None
    openid: Optional[str] = None
    uid: Optional[str] = None
    uid_list: Optional[str] = None
