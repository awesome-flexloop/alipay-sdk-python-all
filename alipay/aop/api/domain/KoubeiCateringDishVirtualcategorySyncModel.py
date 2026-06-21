#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishVirtualCatetorySimplifyInfo import KbdishVirtualCatetorySimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishVirtualcategorySyncModel(AlipayModel):
    catetory_info: Optional[KbdishVirtualCatetorySimplifyInfo] = None
