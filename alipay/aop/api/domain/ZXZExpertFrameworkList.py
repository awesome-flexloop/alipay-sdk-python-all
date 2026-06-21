#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FinFrameworkDetail import FinFrameworkDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZXZExpertFrameworkList(AlipayModel):
    framework_list: Optional[List[FinFrameworkDetail]] = None
    type_name: Optional[str] = None
