#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApiInfoVO import ApiInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ManjiangTestabc(AlipayModel):
    json: Optional[str] = None
    ssddf: Optional[ApiInfoVO] = None
    sss_2: Optional[ApiInfoVO] = None
    t: Optional[str] = None
    t_openid: Optional[str] = None
