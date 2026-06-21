#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileSdkUsedDTO(AlipayModel):
    permission_id: Optional[str] = None
    permission_name: Optional[str] = None
    sdk_used_num: Optional[str] = None
