#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MdCodeInfoDTO(AlipayModel):
    code_status: Optional[str] = None
    code_value: Optional[str] = None
    expire_time: Optional[str] = None
    time_stamp: Optional[str] = None
