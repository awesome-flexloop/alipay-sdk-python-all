#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupBaseInfoVO import GroupBaseInfoVO
from alipay.aop.api.domain.GroupInstanceInfoVO import GroupInstanceInfoVO
from alipay.aop.api.domain.GroupWelcomeMsgVO import GroupWelcomeMsgVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupGroupinfoCreateModel(AlipayModel):
    group_base_info: Optional[GroupBaseInfoVO] = None
    group_instance_info: Optional[GroupInstanceInfoVO] = None
    welcome_msg: Optional[GroupWelcomeMsgVO] = None
