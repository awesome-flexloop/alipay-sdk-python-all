#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DecisionExtInfo import DecisionExtInfo
from alipay.aop.api.domain.UserAccessInfo import UserAccessInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderSnssmsaccessQueryModel(AlipayModel):
    activity_code: Optional[str] = None
    decision_ext_info: Optional[DecisionExtInfo] = None
    user_access_info: Optional[UserAccessInfo] = None
