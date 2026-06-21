#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MrchCrmUser import MrchCrmUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantUserUploadModel(AlipayModel):
    user_list: Optional[List[MrchCrmUser]] = None
