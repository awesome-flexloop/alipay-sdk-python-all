#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupWelcomeMsgVO import GroupWelcomeMsgVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupWelcomemsgModifyModel(AlipayModel):
    group_ids: Optional[str] = None
    welcome_msg: Optional[GroupWelcomeMsgVO] = None
