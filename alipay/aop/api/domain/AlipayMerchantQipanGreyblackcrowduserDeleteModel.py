#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QipanGreyBlackCrowdUser import QipanGreyBlackCrowdUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanGreyblackcrowduserDeleteModel(AlipayModel):
    crowd_code: Optional[str] = None
    user_list: Optional[List[QipanGreyBlackCrowdUser]] = None
