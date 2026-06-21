#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CallUserInfo import CallUserInfo
from alipay.aop.api.domain.ContactStrategy import ContactStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageCallCreateModel(AlipayModel):
    contact_strategy: Optional[ContactStrategy] = None
    contact_type: Optional[str] = None
    user_infos: Optional[List[CallUserInfo]] = None
