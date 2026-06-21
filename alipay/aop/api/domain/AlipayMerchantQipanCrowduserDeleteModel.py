#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QipanMerchantCrowdUser import QipanMerchantCrowdUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowduserDeleteModel(AlipayModel):
    crowd_code: Optional[str] = None
    user_list: Optional[List[QipanMerchantCrowdUser]] = None
