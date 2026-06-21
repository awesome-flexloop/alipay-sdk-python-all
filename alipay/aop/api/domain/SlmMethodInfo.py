#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServeParamInfo import ServeParamInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SlmMethodInfo(AlipayModel):
    method_desc: Optional[str] = None
    method_name: Optional[str] = None
    param_info_list: Optional[ServeParamInfo] = None
