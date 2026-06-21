#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QipanMerchantCrowdUser import QipanMerchantCrowdUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowdCreateModel(AlipayModel):
    apply_channel_list: Optional[str] = None
    crowd_desc: Optional[str] = None
    crowd_name: Optional[str] = None
    external_crowd_code: Optional[str] = None
    hidden: Optional[str] = None
    user_list: Optional[List[QipanMerchantCrowdUser]] = None
