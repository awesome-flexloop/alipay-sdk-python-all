#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Operator import Operator
from alipay.aop.api.domain.SlmMethodInfo import SlmMethodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SlmServiceAtomicInfoVO(AlipayModel):
    operate: Optional[str] = None
    operate_desc: Optional[str] = None
    operator: Optional[Operator] = None
    slm_service_atomic_info_list: Optional[SlmMethodInfo] = None
    type: Optional[str] = None
