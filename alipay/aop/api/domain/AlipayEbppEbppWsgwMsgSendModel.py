#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppWsgwMsgSendModel(AlipayModel):
    province_code: Optional[str] = None
    secret_content: Optional[str] = None
    type_code: Optional[str] = None
