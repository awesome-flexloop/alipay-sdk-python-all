#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IcrowdUseParam import IcrowdUseParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceIcrowdUseModel(AlipayModel):
    icrowd_use_param: Optional[IcrowdUseParam] = None
