#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LinkMallCallBackInfo import LinkMallCallBackInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneYebEntityequityVerifyModel(AlipayModel):
    appid: Optional[str] = None
    info: Optional[LinkMallCallBackInfo] = None
    signature: Optional[str] = None
