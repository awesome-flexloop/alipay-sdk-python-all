#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskAppinfoDetectModel(AlipayModel):
    app_info_list: Optional[str] = None
    extend_params: Optional[str] = None
    source: Optional[str] = None
