#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PintuanUserInfo import PintuanUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PintuanUserInfos(AlipayModel):
    pintuan_user_info_list: Optional[PintuanUserInfo] = None
