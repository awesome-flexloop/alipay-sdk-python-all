#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnvInfo import EnvInfo
from alipay.aop.api.domain.ItemDetail import ItemDetail
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderConsultModel(AlipayModel):
    buyer_identity: Optional[UserIdentity] = None
    env_info: Optional[EnvInfo] = None
    item_list: Optional[List[ItemDetail]] = None
