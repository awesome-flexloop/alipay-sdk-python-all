#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QipanGreyBlackCrowdUser import QipanGreyBlackCrowdUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanGreyblackcrowdCreateModel(AlipayModel):
    crowd_desc: Optional[str] = None
    crowd_name: Optional[str] = None
    external_crowd_code: Optional[str] = None
    tags: Optional[str] = None
    user_list: Optional[List[QipanGreyBlackCrowdUser]] = None
