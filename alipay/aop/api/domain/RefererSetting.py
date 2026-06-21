#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefererSetting(AlipayModel):
    enabled: Optional[str] = None
    no_refer_access: Optional[str] = None
    refer_list: Optional[str] = None
    refer_type: Optional[str] = None
